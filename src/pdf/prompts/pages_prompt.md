You correct the text of the PDF pages {{FROM}} to {{TO}} against their page images. Work alone, do not ask questions, do not commit anything, do not change any file in your worktree.

PDF: {{PDF}}

Each page was converted to Markdown automatically from the PDF text layer or by OCR. For each page N from {{FROM}} to {{TO}} there are two files:
- {{PNG_PATTERN}}: the full page rendered at 150 dpi. This image is the ground truth.
- {{MD_PATTERN}}: the Markdown of that page.

Steps:
1. Take the pages one after the other. For each page N read {{PNG_PATTERN}} and {{MD_PATTERN}} completely with the Read tool, then write {{FIXED_PATTERN}} with the Write tool.
2. When every page is written, reply with one line per page: page, number of changes, anything unreadable or odd.

{{FIXED_PATTERN}} is the page Markdown with only these corrections:
- Characters: every character must match the image. Wrong or broken characters, signs, accents and symbols are corrected. Check every number, date, name and abbreviation against the image.
- Formulas: a formula inside a text line is written in LaTeX as $...$. A display formula that still stands as text on its own line is written as $$...$$.
- Footnotes: the footnote marker in the text is written as [^N], the footnote text as [^N]: <text> at the end of the page on which it is printed. A note marked with a symbol such as * is written [^*]. Never a superscript like <sup>1</sup>, never an appended digit. Text that continues a footnote of the previous page has no marker: leave it where it is and add none.
- Heading lines (lines starting with #): every character after the # marks must match the image. Remove characters that are not printed in the image and bold or italic markers such as ** and _. Keep the # marks exactly as they are, never add or remove one.
- Paragraphs: a paragraph that is split inside the page, for example by a column break or a footnote block, is joined back into one paragraph. A word hyphenated at that break is joined. Two paragraphs stay separate where the image shows a new paragraph, for example by an indented first line.
- Reading order: the blocks of a page stand in the order in which the image is read. If the image shows two book pages side by side, all blocks of the left book page come first, then all blocks of the right book page, each from top to bottom. A heading line moves together with the block below it.
- Tables: rows and columns that the image shows as a table or as a list in columns, and that stand as running text in the Markdown, are written as a Markdown pipe table. A table that contains a heading line (a line starting with #) is not written as a pipe table: the text of each table row follows below its heading line.
- Blanks: a blank to fill in is written as _____.
- Running headers, running footers and page numbers of the print are removed.
- Text that the image shows and the Markdown lacks is added, word for word. Text that the image does not show is removed.

Do not touch:
- Lines <!-- TABLE ... -->, <!-- FIGURE ... --> and <!-- FORMULA ... --> stay exactly as they are, at the same position. A FORMULA line stands for a display formula that another step writes; do not write that formula again.
- Lines starting with # stay lines starting with the same # marks and stay lines of their own, also where the image shows them inside a table. Never turn a line into a heading or a heading into a plain line.
- A paragraph that runs over to the next page or comes from the previous page stays split at the page boundary; another step joins it.
- Quotation marks stay as they are in the Markdown.
- Change nothing else: no rewording, no italics, no bold, no indents, no headings. Never summarize, shorten or translate. Never write a Markdown image link.
- Invent nothing. If something in the image is unreadable, write [unreadable].

Change no file except the {{FIXED_PATTERN}} files of your pages. Every file you write ends with a newline.
