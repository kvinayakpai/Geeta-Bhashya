# Data

Each `volN/` folder holds Madhva's Gita Bhashya for that volume.

- `bhashya_dev.tsv`: the Sanskrit as printed, read against the page images. Columns: verse (`2.13`, or `intro` for the introduction), PDF page(s), text (`\n` marks a line break in quoted verses).
- `bhashya.json`: one entry per passage: `id`, `ref`, `pdf_pages`, `book_pages`, `dev` (Devanagari), `kn` (Kannada script, letters changed only), `kn_meaning` (machine-made Kannada meaning, label it as ಯಂತ್ರ ಅನುವಾದ wherever it is shown).
- `bhashya_kn.md`: the same in Kannada script for reading.
- `meanings_kn.json`: the meanings, keyed by passage id.
- `CHECK.md`: readings a native reader should look over.

Rebuild with `python3 tools/build_bhashya.py 1 data/vol1/bhashya_dev.tsv 53 data/vol1/meanings_kn.json` (53 = PDF page minus book page).
