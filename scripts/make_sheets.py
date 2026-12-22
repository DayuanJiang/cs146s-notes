"""Contact sheets of 4 slides each (2 by 2). usage: make_sheets.py <lecture_src_dir>"""
import sys
from pathlib import Path
from PIL import Image

lec = Path(sys.argv[1])
pages = sorted((lec / "pages").glob("p*.jpg"), key=lambda p: int(p.stem[1:]))
(lec / "sheets").mkdir(exist_ok=True)
w = 800
for k in range(0, len(pages), 4):
    ims = [Image.open(p).convert("RGB") for p in pages[k:k + 4]]
    h = round(w * ims[0].height / ims[0].width)
    sheet = Image.new("RGB", (w * 2, h * 2), "white")
    for j, im in enumerate(ims):
        sheet.paste(im.resize((w, h)), ((j % 2) * w, (j // 2) * h))
    sheet.save(lec / "sheets" / f"sheet{k // 4 + 1:02d}.jpg", quality=80)
print(len(pages), "pages", (len(pages) + 3) // 4, "sheets")
