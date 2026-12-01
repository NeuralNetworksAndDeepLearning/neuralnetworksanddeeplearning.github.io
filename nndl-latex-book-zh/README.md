# Neural Networks and Deep Learning — LaTeX book edition

Michael Nielsen's *Neural Networks and Deep Learning* (web edition, Oct 2018), typeset as a book from the Markdown conversion. `Neural-Networks-and-Deep-Learning.pdf` is the compiled result (287 pages, 7 × 10 in).

## Build

Requires XeLaTeX (or LuaLaTeX) with a standard TeX Live / MiKTeX install. The fonts are bundled in `fonts/`, so nothing needs installing system-wide.

```
latexmk main.tex          # uses .latexmkrc (XeLaTeX)
# or: xelatex main.tex  (run three times for the contents and cross-references)
```

On Overleaf: upload the folder and set *Menu → Compiler → XeLaTeX*.

## Layout

```
main.tex                 preamble (page, fonts, colours, headings, code style) + book order
chapters/titlepage.tex   title page and copyright/licence page
chapters/front.tex       What this book is about · On the exercises and problems
chapters/ch1.tex … ch6.tex
chapters/appendix.tex    Appendix: Is there a simple algorithm for intelligence?
chapters/back.tex        Acknowledgements · Frequently Asked Questions
figures/diagrams/        diagrams redrawn in TikZ from the original images (vector, crisp at any zoom)
figures/pdf/             102 images extracted from the original PDF (named p<page>-x<object>.png)
figures/latex-edition/   55 figures with no counterpart in the PDF (interactive on the website)
figures/tikz/            34 plots drawn natively with pgfplots (interactive on the website)
fonts/                   Gelasio, Liberation Sans, Liberation Mono (SIL Open Font License)
```

## Design (matched to the original)

- **Body:** Gelasio, a Georgia-metric typeface (the web book is set in Georgia, including its old-style numerals). **Math:** Computer Modern, as MathJax renders it. **Headings:** Liberation Sans (Arial metrics). **Code:** Liberation Mono (Courier New metrics).
- **Colours** are sampled from the original pages: navy chapter banners (`#1C3950`), blue exercise headings and links (`#2A6EA6`), and the website's Pygments code colours (green bold keywords, red strings, teal italic comments on a light-grey panel).
- Sections are unnumbered, as on the website. Equations keep the book's numbers (1)–(125) and (BP1)–(BP4); every "Equation (N)" in the text is a live link.
- Change the trim size in the `geometry` line of `main.tex` (e.g. `a4paper`); colours are the `\definecolor` lines.

## Licence

The book is © Michael Nielsen under the Creative Commons Attribution-NonCommercial 3.0 Unported License: you may copy, share, and build on it with attribution, but not sell it. This edition carries the same licence. The bundled fonts are under the SIL Open Font License (see `fonts/`).
