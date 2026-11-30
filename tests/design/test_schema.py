"""L1-06: data contracts from any stack (docs/any-legacy.md, section 5.4). SQL DDL is read with no model; entity classes
by a checked model step; the target stack's types apply as today."""
import os
import re
import tempfile
import unittest
from unittest import mock

from reframe.core.runfolder import new_run
from reframe.design import contracts, schema
from reframe.source import profile
from tests import stacks
from tests.reconcile.test_decide import FakeClaude

DDL = """-- the shop's schema
CREATE TABLE CUSTOMER (
  ID BIGINT NOT NULL,
  NAME VARCHAR(40) NOT NULL,
  CREDIT DECIMAL(9,2) DEFAULT 0,
  JOINED DATE,
  ACTIVE BOOLEAN,
  PRIMARY KEY (ID)
);
CREATE TABLE IF NOT EXISTS ORDERS (
  ID BIGINT PRIMARY KEY,
  CUSTOMER_ID BIGINT NOT NULL REFERENCES CUSTOMER(ID),
  TOTAL NUMERIC(10, 2),
  NOTE TEXT,
  CONSTRAINT FK_X FOREIGN KEY (CUSTOMER_ID) REFERENCES CUSTOMER (ID)
);
"""
JAVA_FIELD = re.compile(r"private\s+(\w+)\s+(\w+)\s*;")
CS_FIELD = re.compile(r"public\s+(\w+)\s+(\w+)\s*\{\s*get;")
NEUTRAL = {"String": "text", "string": "text", "int": "integer", "Long": "integer", "BigDecimal": "decimal", "decimal": "decimal"}


def read_entities(data):
    """What the step answers: each class's fields as declared, with the lines they are on."""
    files = []
    for f in data["files"]:
        rows = [r.strip().partition(" ") for r in f["lines"].splitlines()]
        found, fields, line_of = None, [], 0
        for n, _, line in rows:
            m = re.search(r"class\s+(\w+)", line)
            if m and found is None:
                found, line_of = m.group(1), int(n)
            for pattern in (JAVA_FIELD, CS_FIELD):
                for t, name in pattern.findall(line):
                    fields.append({"name": name, "type": t, "neutral": NEUTRAL.get(t, "text"), "length": 40 if name in ("customer", "Customer") else 0,
                                   "digits": 0, "scale": 0, "key": "primary" if name in ("id", "Id") else "", "required": name in ("customer", "Customer"),
                                   "line": int(n)})
        entities = [{"name": found, "table": "ORDERS" if "ORDERS" in f["lines"] else "Orders" if "Orders" in f["lines"] else "", "line": line_of,
                     "fields": fields}] if found and fields else []
        files.append({"file": f["file"], "entities": entities})
    return {"files": files}


def misplaced(data):
    answer = read_entities(data)
    for f in answer["files"]:
        for e in f["entities"]:
            for x in e["fields"]:
                x["line"] = e["line"]  # the class's line, not the field's
    return answer


class DdlTest(unittest.TestCase):
    def test_tables_columns_types_keys_with_no_model(self):
        found = {c["copybook"]: c for c in schema.tables(DDL, "db/schema.sql", contracts.stack_types(None))}
        self.assertEqual(sorted(found), ["CUSTOMER", "ORDERS"])
        customer = {f["name"]: f for f in found["CUSTOMER"]["records"][0]["fields"]}
        self.assertEqual([f for f in customer], ["ID", "NAME", "CREDIT", "JOINED", "ACTIVE"])  # the PRIMARY KEY clause is a key, not a column
        self.assertEqual((customer["NAME"]["type"], customer["NAME"]["length"], customer["NAME"]["nullable"], customer["NAME"]["line"]), ("text", 40, False, 4))
        self.assertEqual((customer["CREDIT"]["type"], customer["CREDIT"]["digits"], customer["CREDIT"]["scale"]), ("decimal", 9, 2))
        self.assertEqual(customer["CREDIT"]["says"], "decimal, 7 integer and 2 fraction digits")
        self.assertEqual((customer["JOINED"]["says"], customer["ACTIVE"]["says"]), ("date", "true or false"))
        self.assertEqual(customer["ID"]["key"], "primary")
        orders = {f["name"]: f for f in found["ORDERS"]["records"][0]["fields"]}
        self.assertEqual(orders["ID"]["key"], "primary")
        self.assertEqual(orders["CUSTOMER_ID"]["key"], "foreign: CUSTOMER(ID)")
        self.assertEqual(orders["NOTE"]["says"], "text")
        self.assertEqual(found["ORDERS"]["how"], "SQL DDL, read with no model")

    def test_the_target_stacks_types_apply_as_today(self):
        types = contracts.stack_types(contracts.parse_stack("React; Java 21 with Spring Boot; PostgreSQL"))
        found = {c["copybook"]: c for c in schema.tables(DDL, "db/schema.sql", types)}
        customer = {f["name"]: f for f in found["CUSTOMER"]["records"][0]["fields"]}
        self.assertEqual(customer["NAME"]["stack"], {"code": "String", "column": "VARCHAR(40)"})
        self.assertEqual(customer["CREDIT"]["stack"], {"code": "BigDecimal", "column": "NUMERIC(9,2)"})
        self.assertNotIn("stack", customer["JOINED"])  # no type table names a date: the neutral type stands

    def test_an_sql_integer_by_its_width_not_its_digits(self):  # L1-09: JPetStore's qty int had become a BIGINT
        types = contracts.stack_types(contracts.parse_stack("React; Node.js with NestJS (TypeScript); PostgreSQL"))
        ddl = "CREATE TABLE INVENTORY (\n  ITEMID VARCHAR(10) NOT NULL,\n  QTY INT NOT NULL,\n  SEEN BIGINT,\n  RANK SMALLINT\n);\n"
        fields = {f["name"]: f for f in schema.tables(ddl, "db/schema.sql", types)[0]["records"][0]["fields"]}
        self.assertEqual(fields["QTY"]["stack"], {"code": "number", "column": "INTEGER"})
        self.assertEqual(fields["SEEN"]["stack"], {"code": "number", "column": "BIGINT"})
        self.assertEqual(fields["RANK"]["stack"]["column"], "INTEGER")
        java = contracts.stack_types(contracts.parse_stack("React; Java 21 with Spring Boot; PostgreSQL"))
        fields = {f["name"]: f for f in schema.tables(ddl, "db/schema.sql", java)[0]["records"][0]["fields"]}
        self.assertEqual((fields["QTY"]["stack"]["code"], fields["SEEN"]["stack"]["code"]), ("int", "long"))

    def test_a_mapper_that_holds_sql_uses_the_tables_it_names(self):  # L1-09: JPetStore's inventory is read in ItemMapper.xml
        with tempfile.TemporaryDirectory() as tmp:
            root = stacks.write(__import__("pathlib").Path(tmp), {
                "src/main/resources/db/schema.sql": "CREATE TABLE INVENTORY (\n  ITEMID VARCHAR(10) NOT NULL,\n  QTY INT NOT NULL\n);\n",
                "src/main/resources/demo/ItemMapper.xml": "<mapper>\n  <select id=\"getInventoryQuantity\">\n    SELECT QTY FROM INVENTORY WHERE ITEMID = #{itemId}\n"
                                                           "  </select>\n</mapper>\n",
                "src/main/resources/demo/log4j2.xml": "<Configuration><Logger name=\"inventory\"/></Configuration>\n"})
            found = {c["copybook"]: c for c in schema.tables((root / "src/main/resources/db/schema.sql").read_text(), "src/main/resources/db/schema.sql",
                                                             contracts.stack_types(None))}
            used = schema.uses(root, found)
            self.assertEqual(used, {"SRC/MAIN/RESOURCES/DEMO/ITEMMAPPER.XML": {"INVENTORY": "table"}})  # a file with no SQL in it names no table


class EntityGapsTest(unittest.TestCase):
    """L1-09: what eShopModernizing's Python build found missing in the entity contracts."""

    def test_the_classes_a_data_context_names_are_read_too(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = stacks.write(__import__("pathlib").Path(tmp), {
                "App/Models/CatalogDBContext.cs": "public class CatalogDBContext : DbContext {\n  public DbSet<CatalogItem> CatalogItems { get; set; }\n"
                                                  "  public IDbSet<CatalogBrand> CatalogBrands { get; set; }\n}\n",
                "App/Models/CatalogItem.cs": "public class CatalogItem {\n  public int Id { get; set; }\n  public int AvailableStock { get; set; }\n}\n",
                "App/Models/CatalogBrand.cs": "public class CatalogBrand {\n  public int Id { get; set; }\n}\n",
                "App/Models/Unrelated.cs": "public class Unrelated { }\n"})
            self.assertEqual(schema.named_entities(root, ["App/Models/CatalogDBContext.cs"]), ["App/Models/CatalogBrand.cs", "App/Models/CatalogItem.cs"])

    def test_a_decimal_with_no_declared_precision_is_not_given_one(self):  # a C# decimal: 18,0 had dropped the cents
        t = schema.from_answer({"neutral": "decimal"})
        self.assertEqual(schema.says(t), "decimal, its precision and scale not declared in the code")
        types = contracts.stack_types(contracts.parse_stack("React; Python 3.12 with FastAPI; PostgreSQL"))
        self.assertEqual(contracts.on_stack(t, types), {"code": "Decimal", "column": "NUMERIC (precision to decide)"})
        declared = schema.from_answer({"neutral": "decimal", "digits": 9, "scale": 2})
        self.assertEqual(contracts.on_stack(declared, types)["column"], "NUMERIC(9,2)")


class EntitiesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        env = mock.patch.dict(os.environ, {"REFRAME_HOME": self.tmp.name})
        env.start()
        self.addCleanup(env.stop)

    def read(self, name, answer=read_entities):
        self.folder = new_run(name.replace("-", ""))
        self.folder.update(project="shop", tools="claude")
        self.legacy = stacks.write(self.folder.root / "claude" / "legacy" / "shop", stacks.FIXTURES[name])
        self.claude = FakeClaude(schema=answer)
        self.claude.root = self.folder.root / "claude"
        return schema.read(self.folder, self.claude, self.legacy, profile.profile_folder(self.legacy), contracts.stack_types(None))

    def test_java_the_schema_and_the_entity(self):
        found = self.read("java")
        self.assertEqual(sorted(found["contracts"]), ["ORDER", "ORDERS"])  # the table, with no model, and the @Entity class, by the step
        self.assertEqual(found["problems"], [])
        entity = found["contracts"]["ORDER"]
        self.assertEqual((entity["kind"], entity["table"], entity["file"]), ("entity", "ORDERS", "src/main/java/org/demo/shop/model/Order.java"))
        fields = {f["name"]: f for f in entity["records"][0]["fields"]}
        self.assertEqual((fields["customer"]["says"], fields["customer"]["line"], fields["id"]["key"]), ("text, 40 characters", 12, "primary"))
        self.assertEqual(fields["total"]["type"], "decimal")
        self.assertEqual([c[0] for c in self.claude.other_calls], ["schema-entities-b1"])
        uses = schema.uses(self.legacy, found["contracts"])
        self.assertEqual(uses["SRC/MAIN/JAVA/ORG/DEMO/SHOP/SERVICE/ORDERSERVICE.JAVA"], {"ORDER": "entity"})  # the service names the class
        self.read_again_is_kept()

    def read_again_is_kept(self):
        before = len(self.claude.other_calls)
        schema.read(self.folder, self.claude, self.legacy, profile.profile_folder(self.legacy), contracts.stack_types(None))
        self.assertEqual(len(self.claude.other_calls), before)  # nothing changed: no step

    def test_dotnet_entities_beside_the_db_context(self):
        found = self.read("dotnet")
        self.assertIn("ORDER", found["contracts"])
        fields = [f["name"] for f in found["contracts"]["ORDER"]["records"][0]["fields"]]
        self.assertEqual(fields, ["Id", "Customer", "Quantity", "Total"])

    def test_a_field_not_on_its_cited_line_is_asked_again_then_left_unread(self):
        found = self.read("java", answer=misplaced)
        self.assertEqual([c[0] for c in self.claude.other_calls], ["schema-entities-b1", "schema-entities-b1-retry"])
        self.assertIn("is not on line", self.claude.other_calls[1][2])
        self.assertEqual(sorted(found["contracts"]), ["ORDERS"])  # the table still stands; the entity is not guessed
        self.assertTrue(any("is not on line" in p for p in found["problems"]))


if __name__ == "__main__":
    unittest.main()
