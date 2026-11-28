# Neural Networks and Deep Learning — Markdown edition

Michael Nielsen, *Neural Networks and Deep Learning* (web edition, last updated Oct 2018), converted from the 281-page PDF into Markdown, one file per part.

## Parts

| Part | PDF pages | File |
|---|---|---|
| 1 | 1–8 | [Front matter: landing page, What this book is about, On the exercises and problems](part-01-front-matter.md) |
| 2 | 9–57 | [Chapter 1: Using neural nets to recognize handwritten digits](part-02-ch1-handwritten-digits.md) |
| 3 | 58–81 | [Chapter 2: How the backpropagation algorithm works](part-03-ch2-backpropagation.md) |
| 4 | 82–170 | [Chapter 3: Improving the way neural networks learn](part-04-ch3-improving-learning.md) |
| 5 | 171–190 | [Chapter 4: A visual proof that neural nets can compute any function](part-05-ch4-visual-proof.md) |
| 6 | 191–210 | [Chapter 5: Why are deep neural networks hard to train?](part-06-ch5-why-hard-to-train.md) |
| 7 | 211–264 | [Chapter 6: Deep learning](part-07-ch6-deep-learning.md) |
| 8 | 265–273 | [Appendix: Is there a simple algorithm for intelligence?](part-08-appendix.md) |
| 9 | 274–281 | [Acknowledgements and FAQ](part-09-acknowledgements-faq.md) |

The matching PDF slices are in `pdf-parts/`. Figures are in `images/`; keep the folder next to the `.md` files so the image links work.

## Conventions

- **Math** is LaTeX: inline `$...$`, display `$$...$$`. Numbered equations keep the book's numbers via `\tag{N}` (`(1)`–`(125)`, plus `(BP1)`–`(BP4)`; multi-line derivations keep one number per line, as in the original), and in-text references such as "Equation (25)" match them. Renders in GitHub, Obsidian, Typora, Jupyter, and VS Code (KaTeX/MathJax). Every formula was checked to parse in KaTeX.
- **Code** is in ```` ```python ```` blocks with the book's original indentation (4 spaces), as printed in the PDF.
- **Footnotes** are Markdown footnotes (`[^n]`), collected at the end of each part.
- **Cross-references** between chapters are relative links to the right part file and heading.

## How it was made

The PDF is a Word export of the book's website. Its prose and code are intact, but the formulas were flattened during that export (e.g. the sigmoid formula reads `11+exp(−∑jwjxj−b)`, every formula is printed twice, matrices are run together), and the interactive plots became strings of numbers. OCR cannot recover formulas from that, so:

- Prose and formulas come from the open-source LaTeX edition of the book (same text and equation numbering), checked paragraph by paragraph against this PDF. Each chapter matches the PDF's wording at 94–97% (word-sequence comparison); the remainder is website navigation text that repeats on every chapter, plus small wording differences between editions.
- Passages that are in the PDF but that the LaTeX edition had dropped were restored (the interactive-diagram instructions in Chapters 3 and 4, two footnotes), about 15 variables that had lost their math formatting were fixed, and five derivations that the LaTeX edition had squeezed onto one line were split back into numbered lines, restoring equations (40), (41), (58), (91), (115), and (117).
- Code blocks were taken from the PDF itself, because the LaTeX edition re-indented and re-wrapped them. Eleven code lines that Word damaged in the PDF (cut off at a `%`, or wrapped) were repaired from the author's original source files.
- Plots that were interactive on the website are static images, redrawn from the LaTeX edition's plot definitions.

Left out on purpose: the website's navigation menu, donation/sponsor boxes, and resource links that the PDF repeats on every chapter's first pages, and PDF pages 278–280, which duplicate "On the exercises and problems".

## License

The book is © Michael Nielsen, released under the [Creative Commons Attribution-NonCommercial 3.0 Unported License](http://creativecommons.org/licenses/by-nc/3.0/): you may copy, share, and build on it with attribution, but not sell it. This conversion carries the same license.

In November 2026 the author took the book's website and its code repository offline, so links in the text to neuralnetworksanddeeplearning.com and to the GitHub code repository may no longer work.
