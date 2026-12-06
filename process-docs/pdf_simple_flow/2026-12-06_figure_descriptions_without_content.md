# Figure descriptions for graphics without content (2026-12-06)

## Run

On 2026-12-06 two APA handouts were converted with the skill websearch-pdf and indexed into `wise2627-reference`, from a session whose project is wise2627 (not a git repo, workers spawned with `PROXY_PROJECT_PATH` set to the websearch project).

- `SGSC_Richtlinie_ApaReferenceGuide_2026` (2 pages): `extract` reported `figures=8 tables=0 headings=8`, `region words missing from the converter text: p2_1=4`. Indexed as 6 chunks.
- `SGSC_Richtlinie_ApaInTextCitationChecklist_2020` (2 pages): `extract` reported `tables=3 figures=0 headings=0 ocr_pages=1`. Indexed as 3 chunks.

Both pages of the reference guide are annotated diagrams: a citation template in large type, coloured annotation boxes around it, thin coloured connector lines from each box to the template element it explains.

## Observation: the figures worker describes decoration and connector lines in full detail

All 8 figure regions of the reference guide were described by the figures worker as the prompt demands ("every label and every box text, the relations between the elements"). None of the 8 regions carries content of its own:

- 1 region is the APA Style logo.
- 1 region is the decorative ornament in the page header.
- 6 regions are fragments of the connector lines between annotation boxes and template elements.

Observed output for the ornament:

> The picture is a decorative ornament without text. Two large curved flourishes in shades of mauve and purple sweep across a pale lavender background. The left flourish forms a large curl at the left edge, and the right flourish is a long tapering swash that runs from the upper middle down toward the bottom and ends in a curl at the upper right.

Observed output for a connector fragment:

> The picture is a fragment of a diagram. A pink band runs across the top. A pink diagonal line runs from the lower edge of the band down to the right and meets the top edge of a pink-outlined rectangle at the bottom right. A blue-outlined rectangle sits at the bottom left, and both boxes are cut off at the bottom edge. No words are visible.

Observed output for a connector fragment whose crop cuts through a neighbouring box:

> ... a box with a blue-violet outline holds lines of text cut off at its right edge, reading "Pro", "in w", "Cap", "of t", "title", "of t", "Als" and "Ital".

The actual content of both pages, the three templates and every annotation text, was already present as plain text lines in the page Markdown. Each annotation text names the element it refers to ("Italicize the volume number."), so the connector lines are not needed to assign a box to its element.

## Consequence in the sample loop

The sampling worker removed these descriptions in both runs and classified them as `invented_text` ("figure description of a pink-band diagram fragment not on the page image"). The classification is wrong, the lines are on the page. The orchestrator therefore treated the removals as not genuine under the skill's criterion (text before deviates from the page image, text after matches it):

- Run 1, page 1: the excerpt held one genuine correction (logo swash "dark purple" corrected to "black") and four removals. The orchestrator restored the four descriptions in `excerpt_1.md` by hand, regenerated the report and closed the run with the logo correction applied.
- Run 2, page 2: the excerpt held only two removals. Closed with `--reject <BATCH_DIR>:2`, `corrections applied 0, rejected 1`.

Result: all 8 descriptions were published and indexed. Two workers and one orchestrator repair were spent on text that carries nothing.

## Decision of the user on 2026-12-06

The user read the restored connector descriptions in the diff and asked whether the citation rules can be derived from them. They cannot. His decision:

- A detailed figure description only makes sense when the graphic carries content.
- Pure form elements, his example being bands on a page, do not have to be described at all.

The pipeline was not changed on 2026-12-06. The two documents stay indexed with the descriptions.

## What a successor needs to know

- The criterion "matches the page image" does not separate content from decoration. A truthful description of a logo passes every check of the flow.
- The sampling worker's instinct (remove) and the orchestrator rule (restore, because it matches the image) pull in opposite directions on exactly these regions. Any change has to settle both sides, otherwise the sample loop keeps producing removals that the orchestrator rejects.
- Hypothesis, not tested: the region detector that produced the 6 connector fragments splits one diagram into pieces because the template text and the boxes are real text and only the lines remain as graphics.
- The in-text checklist shows the opposite case in the same run: its checkboxes are form elements too, they came through as a table with one stray glyph (`口`, corrected to `☐` in run 1) and caused no figure region at all.

## Two tooling observations from the same run

- Spawn timeout leaves orphans. `worker-cli spawn pdf-SGSC_Richtlinie_ApaReferenceGuide_2026-sample-2-1` ended with `ERROR: spawn_claude_worker: CC did not reach input-ready state within 30s`. The tmux session, the worktree and the branch of that name existed afterwards, the registry entry did not. `worker-cli kill` answered `not found in registry`, a second `spawn` under the same name answered `Branch ... already exists. Clean up first.` The session had come up after the 30 seconds and stood at an empty prompt, it had written no file. The run continued with a worker named `...-sample-2-1b`; the sample step tracks the findings file, not the worker name. The three orphans were left untouched on 2026-12-06.
- `worker-cli wait` from a foreign project. The hook rejects `PROXY_PROJECT_PATH=... worker-cli wait` as a chained call, only the bare command is allowed. Issued bare from the wise2627 directory it ended three times with `aborted`, exit code 143, without reporting any worker. Whether it sees workers that were spawned under the websearch project was not established. The state was read each time with `cli.py pdf status` and `worker-cli list` instead.
