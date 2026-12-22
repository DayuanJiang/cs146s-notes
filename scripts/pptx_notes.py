"""Dump the speaker notes of a deck, one block per slide. usage: pptx_notes.py <pptx> <out.txt>"""
import sys
from pathlib import Path
from pptx import Presentation

out = []
prs = Presentation(sys.argv[1])
for i, s in enumerate(prs.slides, 1):
    t = s.notes_slide.notes_text_frame.text.strip() if s.has_notes_slide and s.notes_slide.notes_text_frame else ""
    hidden = s._element.get("show") == "0"
    if t or hidden:
        out.append(f"===== page {i} {'(hidden)' if hidden else ''}=====\n{t}\n")
Path(sys.argv[2]).write_text("\n".join(out))
print(sys.argv[2], len(prs.slides), "slides", len(out), "with notes")
