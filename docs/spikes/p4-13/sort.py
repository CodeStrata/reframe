"""DFSORT's stand-in for TRANREPT.jcl: SORT FIELDS=(TRAN-CARD-NUM,A), INCLUDE TRAN-PROC-DT between the JCL's dates.
CVTRA05Y: TRAN-CARD-NUM at offset 262 (16 bytes), TRAN-PROC-TS at 304 (its first 10 bytes are the date). 350-byte records."""
import sys
data = open(sys.argv[1], "rb").read()
recs = [data[i:i + 350] for i in range(0, len(data), 350)]
start, end = (sys.argv[3].encode(), sys.argv[4].encode()) if len(sys.argv) > 4 else (b"2022-01-01", b"2022-07-06")
kept = [r for r in recs if start <= r[304:314] <= end]
kept.sort(key=lambda r: r[262:278])  # a stable sort, as EQUALS keeps the input order of equal keys
open(sys.argv[2], "wb").write(b"".join(kept))
print(f"sort: {len(recs)} in, {len(kept)} kept")
