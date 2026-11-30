---
name: websearch-pdf
description:
---

# PDF → MD → Index — Skill

## Pfade

- WEBSEARCH = `/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/cli/websearch`
- WORKFLOW = `WEBSEARCH/venv/bin/python WEBSEARCH/cli.py pdf`
- PDF_MODELS = `WEBSEARCH/config/pdf_models.json`
- PDF_DIR = `/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/cli/rag-cli/data/pdf`
- OUTPUT_DIR = `/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/cli/rag-cli/data/documents/<COLLECTION>/`
- BATCH_DIR = `/tmp/pdf_<STEM>/`
- SPAWN = `MODEL_SELECTION_FILE=PDF_MODELS worker-cli spawn`

## Regeln

**Nach Step 0 läuft der Skill ohne Rückfrage an den User bis zum Report durch.**
- Scheitert ein PDF, notierst du es für den Report und machst mit den übrigen weiter.

**Alle PDFs laufen gleichzeitig, kein PDF wartet auf ein anderes.**
- Der nächste Step eines PDFs startet, sobald seine eigene Voraussetzung erfüllt ist.
- Jeder Befehl nimmt `--batch-dir` mehrfach: Rufe einen Step für alle PDFs, die so weit sind, in einem Aufruf auf.
- Die Ausgabe hat einen Block je PDF, er beginnt mit `batch: <BATCH_DIR>`.

**Jeder Aufruf von WORKFLOW schreibt seine Ausgabe in eine Datei, lies sie danach vollständig.**
- Ein gescheiterter Block endet mit `FAILED (<Klasse>)` und nennt jede Seite und Datei.

**Nach jedem `spawn` und jedem `send` folgt `worker-cli wait`.**

**Es laufen nie mehr als 20 Worker gleichzeitig, über alle PDFs gezählt.**
- Stehen noch Worker aus, wartest du mit `worker-cli wait --timeout 180`.
- Nach jedem Timeout rufst du `status` auf, killst jeden Worker, der `complete` ist, und startest die nächsten.
- Steht kein Worker mehr aus, wartest du ohne Timeout.

**Ein Worker, der idle ist und den `status` als `incomplete` meldet, bekommt seine fehlenden Dateien.**
- Prüfe zuerst mit `worker-cli response pdf-<stem>-<worker> 1`, ob er geblockt ist, siehe Step 3.
- Sonst: `worker-cli send pdf-<stem>-<worker> "Write the missing files: <Dateien aus status>"`

**Endet `apply-outline` oder `assemble` mit `FAILED`, reparierst du jede genannte Stelle selbst und rufst den Schritt erneut auf.**
- Maßstab ist das Seitenbild `BATCH_DIR/page_png/p<n>.png`, bei einer Region `BATCH_DIR/<tables|figures>/<id>.png`.
- Wahrheitsgemäß ist eine Reparatur, wenn die Datei danach dem Seitenbild entspricht, nicht nur der Prüfung.
- Die Prüfdateien `*_missing.txt` und `pages/p<n>_layer.txt` änderst oder löschst du nie.
- Lege vor jeder Änderung eine Kopie `<Datei>.bak` an und notiere jede Reparatur für den Report.
- `image_text_mismatch` reparierst du nicht selbst: Schicke die Zeile der Meldung an den Worker `pdf-<stem>-image-<n>`.
- Ist eine Stelle nicht wahrheitsgemäß reparierbar, stelle jede `.bak` wieder her, kille die Worker des PDFs und notiere den Grund, das PDF wird nicht indexiert.

**Endet `extract` mit `FAILED`, ist das ein nie beobachteter Fall, und das PDF wird nicht indexiert.**

## Workflow

### Step 0 — PDFs festlegen

1. Frage den User nach den PDFs und der Collection, falls er sie nicht genannt hat.
2. Benenne jedes PDF nach seinem Inhalt und sortiere es in ein Projektverzeichnis unter PDF_DIR ein.
   - Muster: Autor + Titel + Jahr in PascalCase, nur Buchstaben, Ziffern und Unterstrich, zum Beispiel `CoenenbergKostenrechnungKostenanalyse_2016.pdf`.
   - Ist unklar, in welches Verzeichnis das PDF gehört, frag den User.

### Step 1 — Extrahieren

1. Rufe `extract` für alle PDFs in einem Aufruf auf, je PDF ein Paar aus `--pdf` und `--batch-dir`.
   ```bash
   WORKFLOW extract --pdf "PDF_DIR/<Projekt>/<STEM>.pdf" --batch-dir BATCH_DIR [--pdf ... --batch-dir ...] > /tmp/pdf_extract.txt 2>&1
   ```
2. Jeder Block nennt unter `spawn now:` und `spawn after apply-outline:` die Worker des PDFs als `<worker>=<Prompt>`.

### Step 2 — Tabellen, Abbildungen, Formeln und Gliederung

1. Starte jeden Worker aus `spawn now:` direkt nacheinander: `SPAWN pdf-<stem>-<worker> <Prompt>`
2. Ist `outline` laut `status` `complete`, rufe `apply-outline` auf und kille den Worker `outline`.
   ```bash
   WORKFLOW status --batch-dir BATCH_DIR [--batch-dir ...] > /tmp/pdf_status.txt 2>&1
   WORKFLOW apply-outline --batch-dir BATCH_DIR [--batch-dir ...] > /tmp/pdf_outline.txt 2>&1
   ```

### Step 3 — Seiten

1. Starte nach `apply-outline` jeden Worker aus `spawn after apply-outline:`, wie in Step 2.
   - Das sind die Seiten-Worker `pages-<a>-<b>` und je Bildseite ein Worker `image-<n>`.
2. Rufe `status` auf, bis jeder Worker des PDFs `complete` ist.

**Ein Worker ist geblockt, wenn seine letzte Antwort `API Error: Output blocked by content filtering policy` zeigt.**
1. Kille ihn und starte für einen Seiten-Worker einen Fallback-Worker, der nur mit dem Edit-Tool repariert.
   ```bash
   WORKFLOW fallback --batch-dir BATCH_DIR --worker <worker> [--batch-dir ... --worker ...] > /tmp/pdf_fallback.txt 2>&1
   SPAWN pdf-<stem>-<worker>-fallback BATCH_DIR/prompt_fallback_<worker>.md
   ```
2. Ist der Fallback-Worker idle und `<worker>` noch `incomplete`, schicke ihm die Dateien aus `status`.
3. Endet `fallback` mit `FAILED` oder wird auch der Fallback-Worker geblockt, wird das PDF nicht indexiert.
   - Ein geblockter Bild-Worker endet in `fallback` mit `fallback_not_observed`.

### Step 4 — Zusammenführen

1. Rufe `assemble` auf, sobald jeder Worker des PDFs `complete` ist.
   ```bash
   WORKFLOW assemble --batch-dir BATCH_DIR [--batch-dir ...] > /tmp/pdf_assemble.txt 2>&1
   ```
2. Jeder Eintrag mit `(footnote)` in der Zeile `page joins` hängt Text der Folgeseite an eine Fußnote an.
   - Endet die Fußnote in `BATCH_DIR/<STEM>.md` laut Seitenbild auf ihrer Seite, setze in `pages/p<n>_fixed.md` einen Punkt an ihr Ende und rufe `assemble` erneut auf.
3. Kille alle übrigen Worker des PDFs.

### Step 5 — Stichprobe

1. Öffne einen Lauf und starte je Prompt aus `part prompts` einen Worker `pdf-<stem>-sample-<k>-<i>`.
   ```bash
   WORKFLOW sample --batch-dir BATCH_DIR [--batch-dir ...] > /tmp/pdf_sample_<k>.txt 2>&1
   ```
2. Hat jeder Teil `samples/run_<k>/findings_part_<i>.md` geschrieben, kille die Worker des Laufs.
   - Steht ein Worker länger als 15 Minuten an derselben Seite, starte ihn mit demselben Prompt neu.
3. Erzeuge den Bericht und lies `BATCH_DIR/samples/run_<k>/report.md` vollständig.
   ```bash
   WORKFLOW sample-report --batch-dir BATCH_DIR [--batch-dir ...] > /tmp/pdf_sample_report_<k>.txt 2>&1
   ```
4. Prüfe jede Korrektur und jeden Fund gegen das Seitenbild.
   - Echt ist eine Korrektur, wenn der Text vorher vom Seitenbild abweicht und nachher ihm entspricht.
   - Ist eine echte Korrektur fehlerhaft oder fehlt zu einem Fund die Korrektur, korrigiere die Excerpt-Datei selbst und erzeuge den Bericht neu.
   - `DUPLICATE` verwirft `sample-close` selbst, bei `WARNING: an inserted text already ends a paragraph` nennst du die Seite mit `--reject`.
5. Schließe den Lauf, `--reject` nennt jede Seite mit unechter Korrektur, bei mehreren PDFs als `BATCH_DIR:<Seite>`.
   ```bash
   WORKFLOW sample-close --batch-dir BATCH_DIR [--batch-dir ...] [--reject <Seite> ...] > /tmp/pdf_sample_close_<k>.txt 2>&1
   ```
6. Die letzte Zeile je PDF sagt, wie es weitergeht: `loop continues` zurück zu 1, `loop ended` weiter zu Step 6.

### Step 6 — Veröffentlichen und Indexieren

1. Rufe `publish` auf. Die Ausgabe nennt je PDF Doppelseiten, Bildseiten und die Läufe der Stichprobe.
   ```bash
   WORKFLOW publish --batch-dir BATCH_DIR [--batch-dir ...] --out-dir <OUTPUT_DIR> > /tmp/pdf_publish.txt 2>&1
   ```
2. Indexiere die Collection, geh idle bis der Lauf fertig ist, und lies das Log vollständig.
   ```bash
   PYTHONUNBUFFERED=1 rag-cli index --collection <COLLECTION> > /tmp/<COLLECTION>_index.log 2>&1
   ```

### Step 7 — Report

1. Schreibe den Report in diesem Format in den Chat und geh idle.
   ```
   PDF-Konvertierung fertig
   Collection: <collection>
   Indexiert: <Zahl> PDFs, <Zahl> Chunks
   Nicht indexiert: <PDF mit Grund, oder "keine">
   Doppelseiten und Bildseiten: <PDF, Seiten mit Klasse aus publish, oder "keine">
   Geblockte Worker: <PDF, Worker, per Fallback repariert oder nicht indexiert, oder "keine">
   Reparaturen: <PDF, Datei, was geändert wurde, oder "keine">
   Stichprobe: <PDF, Läufe, geprüfte Seiten, übernommene und verworfene Korrekturen mit Seite>
   Fehler: <jeder Fehler aus allen Steps, oder "keine">
   ```

