# Data

Each `volN/` folder holds Madhva's Gita Bhashya for that volume.

- `bhashya_dev.tsv`: the Sanskrit as printed, read against the page images. Columns: verse (`2.13`, or `intro` for the introduction), PDF page(s), text (`\n` marks a line break in quoted verses).
- `bhashya.json`: one entry per passage: `id`, `ref`, `pdf_pages`, `book_pages`, `dev` (Devanagari), `kn` (Kannada script, letters changed only), `kn_meaning` (machine-made Kannada meaning, label it as ಯಂತ್ರ ಅನುವಾದ wherever it is shown).
- `bhashya_kn.md`: the same in Kannada script for reading.
- `meanings_kn.json`: the meanings, keyed by passage id.
- `CHECK.md`: readings a native reader should look over.

Rebuild with `python3 tools/build_bhashya.py 1 data/vol1/bhashya_dev.tsv 53 data/vol1/meanings_kn.json` (53 = PDF page minus book page).
Volume 2: `python3 tools/build_bhashya.py 2 data/vol2/bhashya_dev.tsv "1-76:17,77-246:19,247-:17" data/vol2/meanings_kn.json` (the offset changes where the scan repeats or skips pages).
Volume 3: `python3 tools/build_bhashya.py 3 data/vol3/bhashya_dev.tsv "1-376:17,377-600:19,601-:17" data/vol3/meanings_kn.json`.
Volume 4: `python3 tools/build_bhashya.py 4 data/vol4/bhashya_dev.tsv "1-41:28,42-:26" data/vol4/meanings_kn.json`.

Prameyadipika, volume 1: `python3 tools/build_comm.py 1 prameyadipika data/vol1/prameyadipika_dev.tsv 53 data/vol1/prameyadipika_meanings_kn.json` (meanings keyed by block number), then rebuild the site.
Prameyadipika, volume 2: `python3 tools/build_comm.py 2 prameyadipika data/vol2/prameyadipika_dev.tsv "1-76:17,77-246:19,247-:17" data/vol2/prameyadipika_meanings_kn.json`.
Prameyadipika, volume 3: `python3 tools/build_comm.py 3 prameyadipika data/vol3/prameyadipika_dev.tsv "1-376:17,377-600:19,601-:17" data/vol3/prameyadipika_meanings_kn.json`.
Prameyadipika, volume 4: `python3 tools/build_comm.py 4 prameyadipika data/vol4/prameyadipika_dev.tsv "1-41:28,42-:26" data/vol4/prameyadipika_meanings_kn.json`. An anchor ending in `.v` (15.12.v, 17.27.v) ties a piece to a verse that has no bhashya of its own.
