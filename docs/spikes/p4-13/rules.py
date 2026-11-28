"""The reconciled rules of the published CardDemo review (reports/carddemo/reconciled/index.html), for some programs."""
import json, re, sys
t = open(sys.argv[1]).read()
m = re.search(r"const D\s*=\s*(\{.*?\});\s*\n", t, re.S) or re.search(r"<script[^>]*id=\"data\"[^>]*>(.*?)</script>", t, re.S)
D = json.loads(m.group(1))
wanted = set(sys.argv[2].split(","))
out = [r for r in D["rules"] if r.get("program") in wanted]
json.dump(out, open(sys.argv[3], "w"), indent=1)
print(len(out), "rules written")
