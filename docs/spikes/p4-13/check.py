"""P4-13: the reconciled rules for CBTRN02C (posting) and CBACT04C (interest), carried out as their text says, on CardDemo's
own data, compared with what the real programs wrote under GnuCOBOL. Usage: python3 -I check.py <work folder>"""
import collections
import sys
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal
from pathlib import Path

W = Path(sys.argv[1])
D, DATA = W / "run", W / "data"
OVER = {"{": (0, 1), "}": (0, -1), **{c: (i + 1, 1) for i, c in enumerate("ABCDEFGHI")}, **{c: (i + 1, -1) for i, c in enumerate("JKLMNOPQR")}}


def num(field: bytes, scale: int) -> Decimal:
    """A zoned decimal with a trailing overpunch sign, as CardDemo's ASCII data has it."""
    s = field.decode("latin-1")
    sign = 1
    if s and s[-1] in OVER:
        digit, sign = OVER[s[-1]]
        s = s[:-1] + str(digit)
    return Decimal(int(s or 0) * sign).scaleb(-scale)


def records(path, size):
    data = path.read_bytes()
    return [data[i:i + size] for i in range(0, len(data), size)]


def account(r):
    return {"id": r[0:11], "bal": num(r[12:24], 2), "limit": num(r[24:36], 2), "exp": r[58:68].decode(), "credit": num(r[78:90], 2),
            "debit": num(r[90:102], 2), "group": r[112:122].decode().strip()}


def tran(r):
    return {"id": r[0:16], "type": r[16:18], "cat": r[18:22], "amt": num(r[132:143], 2), "card": r[262:278], "orig": r[278:304].decode()[:10]}


xref = {r[0:16]: r[25:36] for r in records(DATA / "XREF.seq", 50)}
accounts = {a["id"]: a for a in map(account, records(DATA / "ACCT.seq", 300))}
tcat = {r[0:17]: num(r[17:28], 2) for r in records(DATA / "TCAT.seq", 50)}
daily = [tran(r) for r in records(DATA / "DALY.seq", 350)]

# ---- CBTRN02C, as the rules say ----------------------------------------------------------------------------------------
expected = {}
for t in daily:
    reason = 0
    acct_id = xref.get(t["card"])
    if acct_id is None:
        reason = 100  # "Reject unknown card number": 100, card not found
    elif acct_id not in accounts:
        reason = 101  # "Reject transaction for unknown account": 101
    else:
        a = accounts[acct_id]
        if a["limit"] < a["credit"] - a["debit"] + t["amt"]:
            reason = 102  # over the limit; "a projection equal to the limit passes"
        if a["exp"] < t["orig"]:
            reason = 103  # expired; "both over the limit and expired: only 103"
    expected[t["id"]] = reason
    if reason == 0:  # "Post transaction to account balances" and the category balance
        a = accounts[acct_id]
        a["bal"] += t["amt"]
        if t["amt"] >= 0:
            a["credit"] += t["amt"]
        else:
            a["debit"] += t["amt"]
        key = acct_id + t["type"] + t["cat"]
        tcat[key] = tcat.get(key, Decimal(0)) + t["amt"]

actual = {r[0:16]: int(r[350:354]) for r in records(D / "DALYREJS.seq", 430)}
posted = {tran(r)["id"] for r in records(D / "TRAN.posted.seq", 350)}
for t in daily:
    actual.setdefault(t["id"], 0 if t["id"] in posted else -1)
agree = sum(expected[k] == actual[k] for k in expected)
print(f"CBTRN02C: {len(daily)} daily transactions; reasons by the rules {dict(collections.Counter(expected.values()))}; "
      f"by the program {dict(collections.Counter(actual.values()))}; the same for {agree} of {len(daily)}")
for k in expected:
    if expected[k] != actual[k]:
        print("  differs:", k.decode(), "rules", expected[k], "program", actual[k])
after = {a["id"]: a for a in map(account, records(D / "ACCT.posted.seq", 300))}
same = sum(after[i]["bal"] == accounts[i]["bal"] and after[i]["credit"] == accounts[i]["credit"] and after[i]["debit"] == accounts[i]["debit"] for i in accounts)
print(f"  accounts after posting: balance and cycle totals the same for {same} of {len(accounts)}")
posted_tcat = {r[0:17]: num(r[17:28], 2) for r in records(D / "TCAT.posted.seq", 50)}
print(f"  category balances after posting: {sum(posted_tcat.get(k) == v for k, v in tcat.items())} of {len(tcat)} the same "
      f"({len(posted_tcat)} in the program's file)")

# ---- CBACT04C, as the rules say ----------------------------------------------------------------------------------------
rates = {r[0:16].decode(): num(r[16:22], 2) for r in records(DATA / "DISC.seq", 50)}
interest = collections.defaultdict(Decimal)
lines = []
for key in sorted(posted_tcat):
    acct_id, ttype, cat = key[0:11], key[11:13].decode(), key[13:17].decode()
    group = after[acct_id]["group"] if acct_id in after else ""
    rate = rates.get(f"{group:10}{ttype}{cat}", rates.get(f"{'DEFAULT':10}{ttype}{cat}", Decimal(0)))  # the group's rate, else DEFAULT
    if rate != 0:
        raw = posted_tcat[key] * rate / 1200  # "balance times rate divided by 1200"
        lines.append((acct_id, raw))
        interest[acct_id] += raw
written = [num(r[132:143], 2) for r in records(D / "SYSTRAN.seq", 350)]
for mode, how in (("truncated", ROUND_DOWN), ("rounded", ROUND_HALF_UP)):
    mine = [raw.quantize(Decimal("0.01"), how) for _, raw in lines]
    print(f"CBACT04C: {len(written)} interest transactions written; by the rules {len(mine)}; amounts the same, {mode} to the cent: "
          f"{sum(a == b for a, b in zip(mine, written))} of {len(written)}")
final = {a["id"]: a for a in map(account, records(D / "ACCT.interest.seq", 300))}
ok = 0
for i, a in final.items():
    total = sum(raw.quantize(Decimal("0.01"), ROUND_DOWN) for acct, raw in lines if acct == i)
    ok += a["bal"] == after[i]["bal"] + total and (i not in interest or (a["credit"] == 0 and a["debit"] == 0))
print(f"  accounts after interest: balance plus the account's interest, and the cycle totals reset where interest posted: {ok} of {len(final)}")

for i, a in final.items():
    total = sum(raw.quantize(Decimal("0.01"), ROUND_DOWN) for acct, raw in lines if acct == i)
    if not (a["bal"] == after[i]["bal"] + total and (i not in interest or (a["credit"] == 0 and a["debit"] == 0))):
        print("  differs:", i.decode(), "before", after[i]["bal"], after[i]["credit"], after[i]["debit"], "interest lines",
              [str(r) for acct, r in lines if acct == i], "program", a["bal"], a["credit"], a["debit"])
