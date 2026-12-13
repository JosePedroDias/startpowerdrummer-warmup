# AGENTS.md — drum transcription workbench (warmup folder)

Notes for future agent sessions working on music-transcription tasks
(sheet-music PDF → LilyPond/MusicXML) and on LilyPond engraving tasks
(output to MIDI, PDF, etc.).

The original references for this engraving were the amazing video from
Russell Holzman (https://youtu.be/mgdHvjJ7ljg?si=EmR97UfyGz73YN2W)
and a PDF transcription from A. Hearth embedded in
https://hearthsheetmusic.weebly.com/drums.html.

## What lives in this folder

| file                                          | what it is                                                                                                                      |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `README.md`                                   | links: YouTube video (mgdHvjJ7ljg) + weebly page                                                                                |
| `gen_warmup_ly.py`                            | **single source of truth**: builds both the LilyPond file and the MusicXML from one note-level spec, with asserts on all totals |
| `startpowerdrummer_warmup.ly`                 | generated score (12 exercises, 42 bars, each a 2-time repeat; two `\score` blocks: layout + `\unfoldRepeats` MIDI)              |
| `startpowerdrummer_warmup.musicxml`           | generated MusicXML 3.1 (validated by MuseScore round-trip)                                                                      |
| `startpowerdrummer_warmup.pdf` / `.midi`      | LilyPond output; MIDI plays every exercise twice (5:36 at 60 bpm)                                                               |
| `startpowerdrummer_warmup.mscz`               | MuseScore project — imported from the MusicXML, then hand-tweaked (editing/playback). Not produced by the generator: re-import if the spec ever changes |
| `LICENSE`                                     | MIT license covering the tooling + docs (`gen_warmup_ly.py`, `README.md`, `AGENTS.md`) |
| `NOTICE`                                      | attribution + scope: the transcribed exercises remain Russell Holzman's / A. Hearth's, reproduced for personal/educational use — NOT MIT |


Regenerate + engrave:

```sh
python3 gen_warmup_ly.py                                   # writes .ly + .musicxml
lilypond -dno-point-and-click startpowerdrummer_warmup.ly # writes .pdf + .midi
```

The generator asserts the invariants: 42 measures, 634 notes + 14 graces,
72 accents, 634 sticking labels, 24 triplet + 48 sextuplet groups, every
bar sums to exactly 4/4. Keep those asserts passing.

## Tools installed on this machine

- **LilyPond 2.26** — `/opt/homebrew/bin/lilypond`. Engraving + MIDI.
  `musicxml2ly` ships with it but only converts MusicXML → LilyPond
  (the wrong direction); LilyPond has **no MusicXML export**.
- **Audiveris 5 (OMR)** — `/Applications/Audiveris.app`. Headless:
  ```sh
  pdftoppm -png -r 300 source.pdf page     # needs ≥300 DPI images
  /Applications/Audiveris.app/Contents/MacOS/Audiveris -batch -export \
      -output outdir page-1.png page-2.png ...
  ```
  Produces `page-N.musicxml` + `.omr` per page. It read note values and
  repeat structure well, but: missed tuplet time-modification on
  sextuplets, misread some triplet groups (called 8ths "quarters"),
  drops all text (sticking lyrics). **Use it as an independent second
  opinion, never as ground truth.** Its per-exercise `REPEAT
  forward/backward` boundaries were decisive for confirming structure.
- **MuseScore 4** — `/opt/homebrew/bin/mscore` (or the app binary).
  Headless convert/validate:
  ```sh
  mscore -o out.musicxml in.musicxml   # round-trip = import test
  mscore -o out.musicxml in.mid        # MIDI import, ground-truth export style
  ```
  Also useful: feed it a MIDI and inspect how it *re-exports* to learn the
  conventions it expects (that's how the snare encoding below was found).
- **Frescobaldi 4.0.8** (brew cask) — LilyPond IDE with score preview.
  Gotchas hit on macOS 26:
  - 4.0.7 **crashed on launch** (`QImage::toCGImage()` hands a stale
    `CGColorSpaceRef` to `CGImageCreate()` → SIGTRAP; same Qt bug that hit
    CopyQ/digiKam/Kate). Fix: `brew upgrade --cask frescobaldi`
    (4.0.8 bundles Qt 6.9.2 — pre-regression, verified stable). Check
    `~/Library/Logs/DiagnosticReports/Frescobaldi-*.ips` to diagnose.
  - Its LilyPond config (`defaults read org.frescobaldi.frescobaldi`,
    keys `lilypondinfo.1.*`) went stale when Homebrew upgraded LilyPond:
    the stored `datadir` pointed into a deleted Cellar version. Keep
    `command` an **absolute path** (`/opt/homebrew/bin/lilypond`) —
    GUI-launched apps don't get `/opt/homebrew/bin` in PATH — and update
    `datadir`/`version`/`mtime` to match, or let Frescobaldi re-detect.
  - Crash reports note the *process's* bundle version — if a test launch
    races a brew upgrade mid-flight you'll see old-version crashes.
- **PyMuPDF** (`python3 -c "import fitz"`) — deep PDF text+vector analysis.
- **poppler**: `pdfinfo`, `pdftotext`, `pdftoppm` (300 DPI renders).
- **xmllint** — well-formedness checks.

## Method that worked for reading engraved-music PDFs

(No image viewing needed/possible — everything below is structural.)

1. **Text layer** with PyMuPDF `rawdict`: per-glyph x/y reveals sticking
   letters (and their spacing clusters → note grouping + barlines),
   tuplet numbers ("3"/"6" in a distinct font), measure numbers at system
   starts, repeat-barline glyphs, accent glyphs. Token x-positions vs
   note x-positions map labels to notes precisely.
2. **Vector drawings** (`page.get_drawings()`): beam rects (thin, wide)
   → note values & beaming (double beams = 16ths, partial second beams =
   16th pairs inside 8th groups); stem rects; grace notes appear as small
   font glyphs (head + flag) in the text layer.
3. **Counts as invariants**: total R/L sticking letters, flam tokens,
   accents, tuplet marks, and measure numbers (1–42) must all reconcile
   between source analysis and generated output. Bar numbers map printed
   systems to bars unambiguously.
4. **Audiveris cross-check** (see above).
5. **Verify the output PDF the same way** (PyMuPDF on the generated PDF:
   system-start bar numbers, tuplet-number counts, sticking counts,
   stem geometry) — this replaces visual proof.

Source gotcha: continuation systems drew some accent glyphs at fixed x
positions (copied layout), so read those as "same note position as the
parallel first-system bar", not literally.

## LilyPond authoring notes (drum notation)

- Wrap music in `\drummode` inside `\new DrumStaff`, or `sn` is "not a
  note name". Drum notes: `sn` (snare).
- Sticking text under notes via a small event function:
  ```lilypond
  st = #(define-event-function (txt) (string?)
    (make-music 'TextScriptEvent 'direction -1 'text (markup #:small txt)))
  ```
- `\repeat volta 2` does **not** unfold in MIDI. For a playalong use two
  scores: one `\layout`, one `\unfoldRepeats … \midi`.
- Tuplet math that closes a 4/4 bar: quarter-triplet group
  `\tuplet 3/2 { sn4 sn4 sn4 }` = 2 beats → two groups/bar; eighth
  triplets = 1 beat/group → four groups/bar; sextuplets
  `\tuplet 6/4 { sn16 ×6 }` = 1 beat → four groups/bar. Triplet drags
  fit one beat as `\tuplet 3/2 { sn8 sn16 sn16 sn8 }`.
- Flams: `\acciaccatura sn8 sn4` (eighth graces match the source).
- `\stemUp` for uniform stems (user preference; source engraved stems down).
  With stems up, neutral-direction accents (`->`) on middle-line drum notes
  resolved *downward* and landed in the sticking row — add
  `\override Staff.Script.direction = #UP` to put all accents above the
  beams (all 72 verified above beam level after the change).
- `\textMark \markup …` for exercise labels; system layout is controlled by
  `SYSTEM_BARS` in the generator (currently: every 4-bar exercise = two
  2-bar systems, the 2-bar exercises = one system — user preference, fills
  each page evenly; the source PDF used one 4-bar system for ex. 1-4).
  Emitted as `\break` / `\noBreak` after bar checks, and mirrored in the
  MusicXML as `<print new-system="yes"/>`.
- `\pageBreak` after every 4th exercise → 3 pages grouped by difficulty
  (1-4 quarters/eighths, 5-8 sixteenths, 9-12 sextuplets); LilyPond then
  spreads the systems to fill each page. The MusicXML mirrors this with
  `<print new-page="yes"/>` at measures 17 and 31.
- `#(set-default-paper-size "letter")` to match the source page size.
- Treat **zero-warning compiles** as the bar: bar-check failures were
  always real transcription bugs (e.g. a 2-beat bar where 4 beats belong).
- `-dno-point-and-click` keeps output PDFs small/clean for git.

## MusicXML notes (the non-obvious parts)

- LilyPond can't produce it, so `gen_warmup_ly.py` emits it directly.
  `<divisions>12</divisions>` per quarter makes every tuplet duration an
  integer (quarter=12, 8th=6, 16th=3; ×2/3 for 3:2, ×4/6 for 6:4).
- **MuseScore maps unpitched notes by staff position onto GM kit
  instruments** — E4 imports as *high timbale*, C4 as *low bongo*, C5 as
  *guiro*, etc. Fix: (a) put every note at display-step `C`, octave `5`
  (MuseScore's own snare-line convention — confirmed by feeding it a
  MIDI of pitch-38 notes and reading its re-export), and (b) add
  `<instrument id="…"/>` to **every** note (graces included), pointing
  at a `<score-instrument>`/`<midi-instrument>` with
  `<midi-channel>10</midi-channel><midi-unpitched>38</midi-unpitched>`.
  Per-note instrument refs are what pin it to Acoustic Snare.
- Sticking → `<lyric number="1">` (imports below the staff in MuseScore).
- Accents → `<articulations><accent/></articulations>`.
- Repeats → `<barline location="left/right"><repeat direction="…"/>`.
  System breaks → `<print new-system="yes"/>`.
- Validation loop that caught every real bug: `xmllint --noout`, then
  `mscore -o rt.musicxml file.musicxml` and re-parse: expect identical
  measure/note/grace/accent/lyric/tuplet/repeat counts, every note bound
  to unpitched 38.
