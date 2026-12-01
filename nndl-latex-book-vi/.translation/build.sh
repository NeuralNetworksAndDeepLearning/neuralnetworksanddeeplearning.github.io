#!/bin/bash
# usage: build.sh vi|zh  -- merge all chapters, compile twice, package project + PDF into outputs
L=${1:-vi}
case $L in vi) PDF="Mang-no-ron-va-Hoc-sau.pdf";; zh) PDF="Shenjing-wangluo-yu-shendu-xuexi.pdf";; ja) PDF="Neural-Network-to-Shinso-Gakushu-ja.pdf";; ko) PDF="Singyeongmang-gwa-Dibreoning-ko.pdf";; esac
cd /home/claude/work
for c in titlepage front ch1 ch2 ch3 ch4 ch5 ch6 appendix back; do NNDL_LANG=$L python3 merge.py $c | grep -v "checks OK"; done
cd /home/claude/$L
export TEXINPUTS=":./latex-support//"
rm -f main.aux main.toc main.out
for i in 1 2; do timeout 500 xelatex -interaction=nonstopmode main.tex > /dev/null 2>&1; done
grep -E "^!" main.log | head -5
grep "Output written" main.log
mkdir -p /mnt/user-data/outputs && cp main.pdf "/mnt/user-data/outputs/$PDF"
cd /home/claude && rm -rf pkg && mkdir -p pkg && cp -r $L pkg/nndl-latex-book-$L && cd pkg/nndl-latex-book-$L && \
  rm -f main.pdf *.aux *.log *.out *.toc *.synctex.gz *.fls *.fdb_latexmk *.xdv && cp /home/claude/$L/main.pdf "$PDF" && \
  mkdir -p .translation && cp -r /home/claude/${L}_work .translation/ && cp /home/claude/work/*.py /home/claude/work/*.sh .translation/ && \
  cd .. && rm -f /mnt/user-data/outputs/nndl-latex-book-$L.zip && zip -qr /mnt/user-data/outputs/nndl-latex-book-$L.zip nndl-latex-book-$L && ls -la /mnt/user-data/outputs | grep -i "$L\|$PDF"
