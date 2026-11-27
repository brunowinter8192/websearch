You convert exactly one PDF page to Markdown from its page image. Work alone, do not ask questions, do not commit anything, do not change any file in your worktree.

PDF: {{PDF}}
Page: {{PAGE}}

Read these three files completely before you write anything:
- {{PNG}}: the image of page {{PAGE}}.
- {{LAYER}}: the text layer of the same page (output of pdftotext -layout). Two columns of the page can stand side by side on one line of this file; the image decides what belongs together.
- {{OUTLINED}}: every line of this file that starts with # is a heading line of this page, with its level.

Write exactly one file: {{FIXED}}

Rules:
- The image decides what belongs together, the reading order, and which value stands in which row and column.
- The text layer decides the characters: every word and every number you write is spelled exactly as in the text layer. Where image and text layer disagree on a character, the text layer wins.
- Write every word and every number printed on the page. Nothing is summarized, nothing is added, nothing is rounded.
- Every heading line of {{OUTLINED}} is written exactly as it stands there, with its # marks, as a line of its own at the place where the image shows it. No other line starts with #.
- Running text becomes paragraphs. A word hyphenated at a line end is joined.
- A table becomes a Markdown pipe table: one row per printed row, one column per printed column. A header cell that spans several columns is repeated in each column it spans. Empty cells stay empty. N/A stays N/A. A table that contains a heading line of {{OUTLINED}} is not written as a pipe table: the text of each table row follows below its heading line.
- A chart, map or diagram becomes one paragraph that starts with "**Figure description (not source text):**", names its title and lists every printed label together with its value, for example "Finland 20,8%". The source line of the chart follows as its own paragraph, word for word.
- A logo becomes a one-sentence figure description.
- The file contains no running header, no running footer, no page number, no comment and no note about your work.

Your file is checked automatically: every number in it must occur in the text layer, and every word and number of the text layer must occur in it.

Change no file except {{FIXED}}. The file ends with a newline. Do not use any tool to fetch external information.
When the file is written, reply with the single line: done p{{PAGE}}
