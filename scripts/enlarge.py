"""Replace a page image by the picture embedded in that slide, for slides whose text is too small to read.

usage: enlarge.py <lectureNN> <page>
"""
import io, sys
from pathlib import Path
import pymupdf
from PIL import Image

root = Path(__file__).parent.parent
lec, n = sys.argv[1], int(sys.argv[2])
page = pymupdf.open(root / "src" / lec / f"{lec}.pdf")[n - 1]
info = max(page.get_image_info(xrefs=True), key=lambda i: (i["bbox"][2] - i["bbox"][0]) * (i["bbox"][3] - i["bbox"][1]))
scale = info["width"] / (info["bbox"][2] - info["bbox"][0])  # render at the picture's own resolution
pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), clip=pymupdf.Rect(info["bbox"]) & page.rect)
Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB").save(root / "lectures" / lec / "img" / f"p{n:02d}.jpg", quality=85)
print(lec, n, pix.width, pix.height)
