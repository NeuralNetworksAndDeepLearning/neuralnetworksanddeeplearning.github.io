$pdf_mode = 5;   # XeLaTeX
$xelatex = 'xelatex -interaction=nonstopmode -synctex=1 %O %S';
# system TeX paths first, then the bundled xeCJK fallback in latex-support/
$ENV{'TEXINPUTS'} = ':./latex-support//';
