# Geeta Bhashya: phased plan

Goal: a new web page that shows each Bhagavad Gita shloka with its meaning, taken
from the `kvinayakpai/Bhagavadgita` repository, and builds Sri Madhvacharya's
Gita Bhashya and its commentaries around it, in Kannada script with Kannada meaning.

Source rule for the whole project: work only from the sources Vinayak shared
(the four volumes below and the Bhagavadgita repository). No outside text, no
outside interpretation, no comparison with other traditions. Kannada script is
a change of script only. Kannada meanings are machine-made and are labelled as
such wherever they appear.

## Status and how to resume (kept current; read this first)

Last updated: 2026-12-27 22:22 UTC, after commit "Bhavadipika vol 3 complete (chapters 4 to 8), in Kannada script".
Live page: https://kvinayakpai.github.io/Geeta-Bhashya/ (every push to main republishes).

### Done and live
| Layer | Kannada script | Kannada meaning (machine-made, labelled ಯಂತ್ರ ಅನುವಾದ) |
|---|---|---|
| Madhva's Bhashya | all 18 chapters (690 passages) | all 18 chapters |
| Prameyadipika (Jayatirtha) | all 18 chapters (702 pieces) | all 702 |
| Bhavapradipika (Padmanabhatirtha) | all 18 chapters (626 pieces) | all 626 |
| Bhavaprakashika (Naraharitirtha) | chapter 1 to 8.4, all this edition has (399) | all 399 |
| Bhavabodha (Raghuttamatirtha, sub-commentary) | all 18 chapters (vol 1: 75, vol 2: 102, vol 3: 107, vol 4: 150) | not started on the page; vol 1 meanings 39 of 75 drafted in `data/vol1/bhavabodha_meanings_kn.json`, not built |
| Bhavadipa (Raghavendratirtha) | all 18 chapters (103 + 134 + 174 + 195; none for ch 1) | not started |
| Vakyarthapradipa (Pandurangi Keshavacharya) | all 18 chapters (25 + 45 + 39 + 52) | not started |
| Bhavaratnakosha (Sumatindratirtha, सु.टि.) | complete: introduction to end of chapter 18 (vol 1: 169, vol 2: 149, vol 3: 241, vol 4: 442) | not started |
| Bhavadipika (Srinivasa, श्री.टि.) | in progress: vols 1-3 done (106 + 147 + 185 pieces); vol 4 next | not started |

### Where the Bhavadipika typing stopped
- Bhavadipika is typed through: vol 3 complete (185 pieces; anchor 1147 is the repeated scan page, 332 is a held piece).
- Bhavadipika next block: vol 4: add sb/v4_bhavadipika_hold.txt, then anchors from the start
- Anchor lists: `tools/subcomm/lists/vV_bhavadipika_anchor.txt` (made with `sb/anchor.py V bhavadipika`). Pieces already typed earlier from other labels are in `vV_bhavadipika_hold.txt` and go in with the volume.
- Push with `K=bhavadipika V=N ./push2.sh "msg" "typed-through" "next" "status-cell"` from the work folder.

### Where the Ratnakosha typing stopped
- Volume 3 (chapters 4 to 8) is complete, through the end of chapter 8 (last block 1880, PDF p 637, with the chapter 8 colophon).
- Next block: none; the Ratnakosha is finished. Next work: Bhavadipika (श्री.टि.) script.
- Volume 4 (chapters 9 to 18) is typed through the end of chapter 18: last block 1952 (PDF p749, closing verses and colophon). Chapters 9 to 18 are complete; the Ratnakosha is finished.

### What is left, in order
1. Ratnakosha vol 3: done (chapters 4 to 8; the 8.10 scan gap is marked).
2. Ratnakosha vol 4: done (chapters 9 to 18; the 9.2 scan gap is marked).
3. Bhavadipika (Srinivasa, श्री.टि.) in Kannada script. Pieces found printed under other labels are held in `tools/subcomm/lists/v*_bhavadipika_hold.txt`.
4. Bhavaprakasha (कृ.टि.) in Kannada script.
5. Labelled Kannada meanings for the six sub-commentaries (Bhavabodha vol 1 first; 39 of 75 drafted).
6. Index note in `index.html` updated after each commentary is finished.

### Rules for the work (from the user)
- Kannada script is a change of script only. No English words in Kannada text.
- Meanings are machine-made and labelled ಯಂತ್ರ ಅನುವಾದ.
- Only the sources the user shares; no outside knowledge, no AI interpretation of the texts, no comparison with other mathas. The book's own discussion of other schools is typed as printed.
- Keep printed text as printed, printed errors and the "?" and ".." marks included; note doubtful readings in the CHECK files. Missing scan pages are marked as gaps.
- Push is automatic for this work. The page does not go in the Bhagavadgita repo.

### Scan gaps
- Vol 2: PDF 77-78 repeat book pp 58-59 (skipped); book pp 228-229 missing (end of 2.71 commentaries, start of the 2.72 bhashya).
- Vol 3: PDF 377-378 repeat PDF 375-376 (skipped); book pp 582-583 missing (8.10 commentaries).
- Vol 4: book pp 14-15 missing (9.2 commentaries; the bhashya is whole).

### How a fresh session resumes the Ratnakosha (or another sub-commentary)
- Sources: the 4 PDFs in the user's Drive folder "bhagavadgita" (vols 2 to 4 in 2 parts each, split by `tools/colab_split_pdfs.py`).
- Page images: render each PDF page to `pgV/pNNN.png` (vol 3 pages are 1065x1442). OCR text (for finding labels only, never for typing) is backed up as `/mnt/project-files/geeta-bhashya/ocr/ocr_volV.tgz`.
- Crop list: `tools/subcomm/lists/vV_ratnakosha_cf.txt`, columns `block page crop-path top bottom`. Crops are re-made from the page images with `tools/subcomm/mkcrops3.py`, `filt.py` and `recrop.py` (see `run3.sh`); the crop is only a guide.
- Anchors: `tools/subcomm/lists/vV_ratnakosha_anchor.txt` (the anchor is the second-to-last field: the bhashya passage the piece hangs under).
- Typing: read the crop and the page image, type the piece in Devanagari, and add it with `python3 tools/subcomm/add.py V ratnakosha < lines`, where each line is `block|pages|text` (literal `\n` between paragraphs and verse lines). Force an anchor with `=ANCHOR:block|pages|text`; `REF.v` (for example `6.27.v`) puts a piece on a verse that has no bhashya of its own. add.py expects to run in a work folder holding `sb/vV_ratnakosha_anchor.txt` and appends to `sb/vV_ratnakosha.tsv`.
- What a piece is: in vols 3 and 4 a piece starts after the label "भावरत्नकोशः (सु.टि.)–" (the label is not typed) and ends at the next commentary label, the next bhashya, or the next verse text. The "गीताक्षरार्थस्तु" / "अक्षरार्थस्तु" paragraphs belong to the Ratnakosha and are typed. Crops often run past the end of a piece or start a page late, so check the page image and the OCR of the next page.
- Build: `sort -t$'\t' -k1,1n vV_ratnakosha.tsv > data/volV/ratnakosha_dev.tsv`, then `python3 tools/build_comm.py V ratnakosha data/volV/ratnakosha_dev.tsv OFFSET` and `python3 tools/build_site.py <path to the Bhagavadgita repo clone>`. Offsets: vol 1 `53`; vol 2 `1-76:17,77-246:19,247-:17`; vol 3 `1-376:17,377-600:19,601-:17`; vol 4 `1-41:28,42-:26`.
- Check: every page whose OCR has a heading matching `^भा\S{0,6}को\S{0,3}\s*\(\s*सु` must have that many typed pieces.
- Typed text so far for vol 3 is also in `tools/subcomm/lists/v3_ratnakosha.tsv`; readings in `data/volV/RATNAKOSHA_CHECK.md`; pieces moved or split in `tools/subcomm/lists/REASSIGN.txt`.
- Backups of the working folder: `/mnt/project-files/geeta-bhashya/` (sb/ holds the typed tsv files, check files and scripts; pd/ the Prameyadipika tools; scan_gaps.tsv).

## The sources

The four PDFs in the Drive folder "Bhagavadgita" are one edition in four parts:
*Gitabhashya of Sri Anandatirtha*, with the commentaries of Sri Padmanabhatirtha,
Sri Naraharitirtha and Sri Jayatirtha and six sub-commentaries, published by the
Vidyadhisha Post-Graduate Sanskrit Research Centre, Bengaluru (2014 to 2019).
The text is Sanskrit in Devanagari. The PDFs are page scans with no text layer.

| File | Covers | Size | Pages | Status |
|---|---|---|---|---|
| GEETA BHASHYA VOL-1 | Introduction (upodghata), chapter 1, chapter 2 verses 1 to 48 | 10.4 MB | 562 | Downloaded, OCR done |
| GEETA BHASHYA VOL-2 | Rest of chapter 2, chapter 3 | 11.4 MB | 587 | Split in Drive (2 parts), downloaded |
| GEETA BHASHYA VOL-3 | Chapters 4 to 8 | 12.4 MB | 638 | Split in Drive (2 parts), downloaded |
| GEETA BHASHYA VOL-4 | Chapters 9 to 18 | 14.4 MB | 750 | Split in Drive (2 parts), downloaded |

Volumes 2 to 4 were over the connector's 10 MB download limit, so they were split
in Drive with `tools/colab_split_pdfs.py` into two parts each and joined again here.
The page numbers run on without a gap across each split.

### What is on each page

Each verse unit in the book has the same layout, which the conversion follows:

1. **Shloka** in bold, numbered `॥ n ॥`.
2. **Bhashya**: Madhvacharya's own text, marked `भाष्यम्–`. Madhva does not
   comment on every verse; some verses have no bhashya.
3. **Commentaries**, each under its own heading:
   - भावप्रदीपिका (Sri Padmanabhatirtha)
   - भावप्रकाशिका (Sri Naraharitirtha)
   - प्रमेयदीपिका (Sri Jayatirtha), the main commentary
   - Six sub-commentaries on the Prameyadipika: भावबोधः (Sri Raghuttamatirtha),
     भावदीपः (Sri Raghavendratirtha), वाक्यार्थप्रदीपः (Sri Pandurangi Keshavacharya),
     भावरत्नकोशः (Sri Sumatindratirtha), भावदीपिका (Sri Srinivasatirtha),
     भावप्रकाशः (Sri Umarji Krishnacharya)

Volume 1 also holds Madhva's introduction to the Gita (upodghata) with the same
commentaries, the editors' preface and English introduction, and a subject index.
The editors' preface, introduction and index are not part of the conversion.

## The base page data

From `kvinayakpai/Bhagavadgita`, file `bannanje_kn.js`
(`window.BANNANJE_VERSE_MEANINGS`): 701 entries keyed `chapter.verse`
(for example `2.11`), each holding the shloka and Bannanje Govindacharya's Kannada
meaning, proofread against the book. The new page reads the shloka and meaning
from there unchanged and keys the bhashya to the same `chapter.verse` keys.

## Phases

### Phase 0: Sources (done)
- Volume 1: downloaded, every page rendered and OCR'd (Sanskrit).
- Volumes 2 to 4: split parts downloaded and joined (587, 638 and 750 pages); every page OCR'd.

### Phase 1: Madhva's Bhashya in Kannada script and Kannada meaning (bhashya done for all 4 volumes; commentaries next)
1. **Segment** each volume into units: introduction sections and, for each
   verse, shloka, bhashya portions and each commentary, with book page and PDF
   page for every piece.
2. **Verify the Sanskrit** of the shlokas and the bhashya against the page
   images, line by line. The OCR is only a first draft. The printed text is kept
   as printed, including its punctuation.
3. **Kannada script**: convert the verified Devanagari to Kannada script with
   `tools/dev2kn.py` (a one-to-one change of letters, nothing else).
4. **Kannada meaning**: a machine-made Kannada meaning of each bhashya portion,
   saying what the Sanskrit says and nothing more, labelled
   "ಯಂತ್ರ ಅನುವಾದ" (machine-made meaning). No English words inside Kannada text.
5. **Push** each batch to this repository as it is finished.

Order: volume 1 (introduction, chapter 1, chapter 2.1 to 2.48), then volumes 2, 3
and 4 as soon as their split copies are available.

### Phase 2: The commentaries (Prameyadipika, Bhavapradipika and Bhavaprakashika done with meanings; Bhavabodha, Bhavadipa, Vakyarthapradipa in script; Ratnakosha in script, complete)
Same steps (segment, verify, Kannada script, Kannada meaning) for the commentary
layers, in this order:
1. प्रमेयदीपिका (Jayatirtha)
2. भावप्रदीपिका and भावप्रकाशिका
3. The six sub-commentaries

Kannada script for every layer comes before Kannada meanings, because script
conversion is automatic once the Sanskrit is verified, while meanings are slow.

### Phase 3: The web page
- A new page in this repository, published with GitHub Pages, modelled on the
  `viewer.html` layout of the Bhagavadgita repository.
- For each verse: shloka and meaning from the Bhagavadgita repository, then
  Madhva's bhashya (Kannada script, with the Kannada meaning under it), then
  each commentary as a section that opens and closes.
- Chapter and verse navigation, and a switch between Kannada script and the
  original Devanagari.
- Every machine-made meaning carries its label. Kannada pages hold no English
  words; Devanagari pages hold no Kannada words.

### Phase 4: Checks
- Every verse key in the bhashya data matches a key in `bannanje_kn.js`.
- No Latin letters inside Kannada or Devanagari text fields.
- Every bhashya portion has its book page so it can be checked against the scan.
- A list of uncertain readings for a native reader to look over.

## Files

| Path | What it holds |
|---|---|
| `PLAN.md` | This plan and its progress log |
| `tools/dev2kn.py` | Devanagari to Kannada script converter |
| `tools/segment.py` | Splits OCR'd pages into verse units and layers |
| `data/volN/` | Per-volume verified text: Devanagari, Kannada script, Kannada meaning |
| `index.html` | The web page (Phase 3) |

## Progress log
- 2026-12-27: Surveyed the repository (empty) and the four volumes. Volume 1
  downloaded and OCR'd (562 pages). Volumes 2 to 4 are over the 10 MB download
  limit. Plan written; Phase 1 started on volume 1.
- 2026-12-27: Volumes 2 to 4 split in Drive by the Colab script (2 parts each),
  downloaded, joined and checked for continuity at each split. 2,537 pages in all.
- 2026-12-27: Phase 1, volume 1 done. Madhva's bhashya (introduction and
  verses 2.11 to 2.48; chapter 1 has no bhashya) read against the page images
  line by line: 107 passages in `data/vol1/bhashya_dev.tsv`. Kannada script and
  machine-made Kannada meanings for all 107 in `data/vol1/bhashya.json` and
  `data/vol1/bhashya_kn.md`. Uncertain readings listed in `data/vol1/CHECK.md`.
  Volume 2 next.
- 2026-12-27: Volume 2 (2.49 to end of chapter 3) done: 147 passages checked
  against the page images, in `data/vol2/`, Kannada script and machine-made
  Kannada meaning for all. The scan is missing book pages 228-229 (start of the
  2.72 bhashya) and repeats two pages; volume 3 has the same pattern. Details
  in `data/vol2/CHECK.md`. Book page numbers now follow a per-range offset
  (`tools/book_page_map.py`, `tools/find_repeated_pages.py`).
- 2026-12-27: Volume 3 (chapters 4 to 8) done: 203 passages checked against
  the page images, in `data/vol3/`, Kannada script and machine-made Kannada
  meaning for all. The scan is missing book pages 582-583 (after 8.10) and
  repeats PDF 377-378. Details in `data/vol3/CHECK.md`. Web page now shows
  chapters 1 to 8. Volume 4 next.
- 2026-12-27: Volume 4 (chapters 9 to 18) done: 233 passages checked against
  the page images, in `data/vol4/`, Kannada script and machine-made Kannada
  meaning for all. The scan is missing book pages 14-15 (9.2 commentaries; the
  bhashya is complete). This edition numbers chapter 13 one ahead of the
  Bhagavadgita repo (it counts Arjuna's question as 13.1); passages are stored
  under the repo numbering. Details in `data/vol4/CHECK.md`. Madhva's bhashya
  is now on the web page for all 18 chapters. Commentaries (Prameyadipika
  first) next.

- 2026-12-27: Prameyadipika volume 1 (introduction to 2.48) typed from the page images, 117 pieces, tied to the bhashya passages, shown on the page in Kannada script. Kannada meanings for it next, then volumes 2 to 4.
- 2026-12-27: Prameyadipika volume 2 (2.49 to the end of chapter 3) typed from the page images, 149 pieces, tied to the bhashya passages, on the page in Kannada script. Readings in data/vol2/PRAMEYADIPIKA_CHECK.md. Volumes 3 and 4 next.
- 2026-12-27: Prameyadipika volume 3 (chapters 4 to 8) typed from the page images, 203 pieces, tied to the bhashya passages, on the page in Kannada script. Readings in data/vol3/PRAMEYADIPIKA_CHECK.md. Volume 4 next.
- 2026-12-27: Prameyadipika volume 4 (chapters 9 to 18) typed from the page images, 233 pieces, tied to the bhashya passages, on the page in Kannada script. The Prameyadipika is now on the page for all 18 chapters (702 pieces). Readings in data/vol4/PRAMEYADIPIKA_CHECK.md. Kannada meanings for it next.
- 2026-12-27: Kannada meanings (machine-made, labelled) for the Prameyadipika volume 1 (introduction to 2.48), all 117 pieces, on the page under each piece. Volumes 2 to 4 next.
- 2026-12-27: Kannada meanings for the Prameyadipika volume 2 (2.49 to the end of chapter 3), all 149 pieces. Volumes 3 and 4 next.
- 2026-12-27: Kannada meanings for the Prameyadipika volume 3 (chapters 4 to 8), all 203 pieces. Volume 4 next.
- 2026-12-27: Kannada meanings for the Prameyadipika volume 4 (chapters 9 to 18), all 233 pieces. The Prameyadipika now has Kannada meanings for all 18 chapters (702 pieces). The other commentaries next.
- 2026-12-27: The first publish of the volume 4 meanings failed on GitHub's side ("try again later"); republished with this commit.
- 2026-12-27: Bhavapradipika (Sri Padmanabhatirtha) volume 1 (introduction to 2.47) typed from the page images, 67 pieces, on the page in Kannada script above the Prameyadipika. The book's block 1 also holds the Bhavaprakashika's opening verses; those go with the Bhavaprakashika.
- 2026-12-27: Bhavapradipika volume 2 (2.49 to the end of chapter 3), 142 pieces. Two blocks left out: block 111 repeats block 108 (the scan repeats PDF pages 77-78), and block 1219 is a Vakyarthapradipa piece.
- Dec 27: Bhavapradipika (Padmanabhatirtha) volume 3, chapters 4 to 8: 189 pieces in Kannada script. Block 1 (empty) and block 1097 (a Vakyarthapradipa piece printed under this heading) were left out. In block 60 (4.6) the Bhavaprakashika text printed inside it is kept aside for the Bhavaprakashika work.
- Dec 27: Bhavapradipika (Padmanabhatirtha) volume 4, chapters 9 to 18: 220 pieces in Kannada script. Blocks 530, 1201 and 1440 were left out: they continue Srinivasa's Bhavadipika (श्री.टि.), one of the sub-commentaries, and are kept for that work. The Bhavapradipika is now in Kannada script for all 18 chapters (618 pieces); its Kannada meanings come next, after the Bhavaprakashika script.
- Dec 27: Bhavaprakashika (Sri Naraharitirtha) typed from the page images and in Kannada script: volume 1 (introduction to 2.48) 92 pieces, volume 2 (2.49 to 3.43) 139, volume 3 (4.1 to 8.4) 168, 399 in all. Volume 4 has none. In this edition the Bhavaprakashika stops at 8.4: its last piece ends with "......" and a colophon whose chapter name is left as dots (PDF p559, book p540). Left out: vol 2 block 109 (sub-commentary text on the repeated PDF pages 77-78); vol 3 p621 "प्रमेयदीपिका (न.टी.)" is a misprinted Prameyadipika label (this edition often prints (न.टी.) after Prameyadipika). Vol 3 block 1510 (7.27) is printed under the Bhavaprakashika label but reads like a sub-commentary gloss; kept as printed.
- Dec 27: Checked every commentary page label in the OCR against the typed pieces. The block finder had skipped 16 pieces, now added from the page images: Bhavaprakashika 2.50, 2.64, 3.17, 3.30, 3.42, 4.15, 5.17, 6.6, 7.27 (second piece), 8.4 (last piece); Prameyadipika 5.24 (third piece) and 10.0, both with Kannada meanings; Bhavapradipika 11.37-41, 12.1 (two pieces), 12.12, 12.20, 13.26-28, 15.3, 15.7-8. No label page is now left without its piece.
- Dec 27: Kannada meanings (machine-made, labelled ಯಂತ್ರ ಅನುವಾದ) done for the Bhavapradipika (all 18 chapters, 626 pieces) and the Bhavaprakashika (chapter 1 to 8.4, 399 pieces). Page footer and introduction note updated. Next: the six sub-commentaries on the Prameyadipika, Kannada script first, then meanings.
- Dec 27: Bhavabodha, Bhavadipa and Vakyarthapradipa in Kannada script for all 18 chapters. Bhavaratnakosha in Kannada script from the introduction to the end of chapter 6 (467 pieces). Status section added at the top of this plan so a new session can resume from the repository.
- Dec 27: Bhavaratnakosha in Kannada script complete for all 18 chapters (1001 pieces). Next: Bhavadipika script.
