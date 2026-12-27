# Geeta Bhashya

Sri Madhvacharya's Gita Bhashya with its commentaries, in Kannada script with a machine-made Kannada meaning, built around the shlokas and meanings of the [Bhagavadgita](https://github.com/kvinayakpai/Bhagavadgita) repository.

See [PLAN.md](PLAN.md) for the phases and progress.

## Web page

`index.html` (GitHub Pages) shows each shloka with its meaning from the
Bhagavadgita repo (Bannanje Govindacharya, Kannada) and Madhva's bhashya done
so far, in Kannada script (Devanagari on a switch), with the machine-made
Kannada meaning labelled. Pages missing from the scanned book are marked where
they fall. Rebuild the page data with
`python3 tools/build_site.py PATH_TO_BHAGAVADGITA_REPO` (writes `site/data.json`).
