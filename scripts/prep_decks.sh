#!/bin/bash
# Split every deck into page images, page text and contact sheets, at most four decks at a time.
cd "$(dirname "$0")/.." || exit 1
one() { n=$1; uv run -q --with pymupdf --with pillow bash -c "python scripts/pdf_extract.py src/lecture$n/lecture$n.pdf src/lecture$n && python scripts/make_sheets.py src/lecture$n" 2>&1 | sed "s/^/lecture$n: /"; mkdir -p "lectures/lecture$n/img" "lectures/lecture$n/content"; cp "src/lecture$n"/pages/*.jpg "lectures/lecture$n/img/"; }
export -f one
printf '%s\n' 01 02 03 04 05 06 07 09 10 11 14 15 16 18 19 | xargs -P 4 -I{} bash -c 'one {}'
