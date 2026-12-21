"""Remove identifying content from a drawing PDF.

Usage: python3 tools/anonymize.py <src.pdf> <out.pdf> <spec.json>

spec.json (kept private, it lists the identifying words):
  {"terms":   ["text to remove wherever it appears", ...],
   "regions": [{"pages": "all" | [0, 3], "rect": [x0, y0, x1, y1], "why": "logo"}, ...],
   "words":   ["short word removed only as a whole word, e.g. agency initials", ...]}
Rects are in PDF points on the page as displayed (origin top-left).

What it does, in order:
  1. Bakes markup annotations into the page, so hand marks stay visible but lose their author data.
  2. Regions: deletes text, pictures and line art inside each rect.
  3. Terms: deletes the matching text (line art under it is kept), and paints the spot white.
  4. Clears document metadata, bookmarks, attached files and links, then rewrites the file.
Deleted content is removed from the file, not covered.
"""
import json, re, sys
import fitz

WHITE = (1, 1, 1)


def norm(s):
    return re.sub(r'\s+', '', s).lower()


def run(src, out, spec_path):
    spec = json.load(open(spec_path))
    terms = sorted({t for t in spec.get('terms', []) if t.strip()}, key=len, reverse=True)
    words = {w.upper() for w in spec.get('words', [])}
    doc = fitz.open(src)
    doc.bake()
    hits, missed = 0, []
    for i, page in enumerate(doc):
        n_reg = 0
        for r in spec.get('regions', []):
            if r['pages'] == 'all' or i in r['pages']:
                page.add_redact_annot(fitz.Rect(r['rect']), fill=WHITE)
                n_reg += 1
        if n_reg:
            page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_PIXELS, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED)
        n_term = 0
        for t in terms:
            for q in page.search_for(t, quads=True):
                page.add_redact_annot(q, fill=WHITE)
                n_term += 1
        for w in page.get_text('words'):
            if words & set(re.split(r'[^A-Z0-9]+', w[4].upper())):
                r = fitz.Rect(w[:4])
                d = min(r.width, r.height) * 0.25   # stay inside the word so stacked neighbours survive
                page.add_redact_annot(r + (d, d, -d, -d), fill=WHITE)
                n_term += 1
        if n_term:
            page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        hits += n_term
        left = norm(page.get_text())
        for t in terms:
            if norm(t) in left:
                missed.append((i, t))
    doc.set_metadata({})
    doc.del_xml_metadata()
    doc.set_toc([])
    for name in list(doc.embfile_names()):
        doc.embfile_del(name)
    for page in doc:
        for link in page.get_links():
            page.delete_link(link)
    doc.save(out, garbage=4, deflate=True, clean=True)
    print(f'{out}: pages {len(doc)}, term hits removed {hits}, terms still present after removal {len(missed)}')
    for i, t in missed:
        print(f'  STILL PRESENT page {i}: {t!r} (text is split or shaped oddly; add a region)')
    return len(missed)


if __name__ == '__main__':
    sys.exit(1 if run(*sys.argv[1:4]) else 0)
