#!/bin/sh
# P4-13 spike: CardDemo's batch cycle under GnuCOBOL, in the container. /w is the harness's work folder (make.py).
W=/w; B=$W/bin; D=$W/run; L=$W/logs
OPTS="-std=ibm -fixed -fsign=EBCDIC -I $W/src/cpy"
export COB_LIBRARY_PATH=$B
run() { # program, then DD=file pairs; prints its return code
  p=$1; shift
  env "$@" $B/$p > $L/$p.out.txt 2>&1; rc=$?
  echo "$p return code $rc; $(wc -l < $L/$p.out.txt) lines of output"
}

step() { echo "== $1"; }
compile() { # name, kind (x or m), source
  if cobc $OPTS -$2 -o $B/$1$( [ "$2" = m ] && echo .so ) "$3" > $L/$1.compile.txt 2>&1; then echo "compiled $1"; else echo "COMPILE FAILED $1: $(grep -m1 error $L/$1.compile.txt)"; fi
}

if [ "$1" = one ]; then
rm -rf $B $D $L; mkdir -p $B $D $L
step "compile"
for p in CBACT01C CBACT02C CBACT03C CBCUS01C CBTRN01C CBTRN02C CBTRN03C CBSTM03A CBEXPORT CBIMPORT; do
  f=$(ls $W/src/cbl/$p.* | head -1); compile $p x "$f"
done
compile CBACT04C m $W/src/cbl/CBACT04C.cbl
compile CBSTM03B m $(ls $W/src/cbl/CBSTM03B.* | head -1)
compile CEE3ABD m $W/stubs/CEE3ABD.cbl
compile COBDATFT m $W/stubs/COBDATFT.cbl
compile RUN04C x $W/stubs/RUN04C.cbl
for u in $W/util/*.cbl; do n=$(basename $u .cbl); compile $n x $u; done

step "load the VSAM files (the JCL's IDCAMS REPRO)"
for n in ACCT CARD XREF CUST DISC TCAT TCTG TTYP; do
  DD_INFILE=$W/data/$n.seq DD_OUTFILE=$D/$n.ksds $B/LOAD$n
done
cp $W/data/DALY.seq $D/DALY.seq


step "read programs"
run CBACT02C DD_CARDFILE=$D/CARD.ksds
run CBACT03C DD_XREFFILE=$D/XREF.ksds
run CBCUS01C DD_CUSTFILE=$D/CUST.ksds
run CBACT01C DD_ACCTFILE=$D/ACCT.ksds DD_OUTFILE=$D/ACCT.pscomp DD_ARRYFILE=$D/ACCT.arryps DD_VBRCFILE=$D/ACCT.vbps

step "POSTTRAN: CBTRN02C posts them"
cp $D/ACCT.ksds $D/ACCT.before.ksds 2>/dev/null; DD_INFILE=$D/ACCT.ksds DD_OUTFILE=$D/ACCT.before.seq $B/DUMPACCT > /dev/null
DD_INFILE=$D/TCAT.ksds DD_OUTFILE=$D/TCAT.before.seq $B/DUMPTCAT > /dev/null
run CBTRN02C DD_DALYTRAN=$D/DALY.seq DD_TRANFILE=$D/TRAN.ksds DD_XREFFILE=$D/XREF.ksds DD_DALYREJS=$D/DALYREJS.seq DD_ACCTFILE=$D/ACCT.ksds DD_TCATBALF=$D/TCAT.ksds
DD_INFILE=$D/TRAN.ksds DD_OUTFILE=$D/TRAN.posted.seq $B/DUMPTRAN
DD_INFILE=$D/ACCT.ksds DD_OUTFILE=$D/ACCT.posted.seq $B/DUMPACCT
DD_INFILE=$D/TCAT.ksds DD_OUTFILE=$D/TCAT.posted.seq $B/DUMPTCAT

step "CBTRN01C: validate the daily transactions (it reads the posted transaction file)"
run CBTRN01C DD_DALYTRAN=$D/DALY.seq DD_CUSTFILE=$D/CUST.ksds DD_XREFFILE=$D/XREF.ksds DD_CARDFILE=$D/CARD.ksds DD_ACCTFILE=$D/ACCT.ksds DD_TRANFILE=$D/TRAN.ksds

step "INTCALC: CBACT04C computes interest, PARM='2022071800'"
run RUN04C DD_TCATBALF=$D/TCAT.ksds DD_XREFFILE=$D/XREF.ksds DD_ACCTFILE=$D/ACCT.ksds DD_DISCGRP=$D/DISC.ksds DD_TRANSACT=$D/SYSTRAN.seq
DD_INFILE=$D/ACCT.ksds DD_OUTFILE=$D/ACCT.interest.seq $B/DUMPACCT

echo "phase one done"
exit 0
fi

if [ "$1" = two ]; then
step "TRANREPT: CBTRN03C on the sorted transactions (the sort ran outside, as DFSORT's stand-in)"
run CBTRN03C DD_TRANFILE=$D/TRAN.sorted.seq DD_CARDXREF=$D/XREF.ksds DD_TRANTYPE=$D/TTYP.ksds DD_TRANCATG=$D/TCTG.ksds \
  DD_DATEPARM=$W/data/DATEPARM.seq DD_TRANREPT=$D/TRANREPT.txt

step "CREASTMT: CBSTM03A writes the statements"
run CBSTM03A DD_STMTFILE=$D/STATEMNT.txt DD_HTMLFILE=$D/STATEMNT.html DD_TRNXFILE=$D/TRAN.ksds DD_XREFFILE=$D/XREF.ksds DD_CUSTFILE=$D/CUST.ksds DD_ACCTFILE=$D/ACCT.ksds
echo "phase two done"
fi
