"""Check an anonymized drawing PDF and render it for a look by eye.

Usage: python3 tools/check_anonymized.py <out.pdf> <spec.json> [<png-dir> [dpi]]

Fails (exit 1) if any term from the spec is still in the text layer (compared with spaces removed),
or if metadata, bookmarks, attached files, annotations or links remain.
With <png-dir>, writes one PNG per page there for the visual check, which this script cannot do.
"""
import json, os, re, sys
import fitz


def norm(s):
    return re.sub(r'\s+', '', s).lower()


def run(pdf, spec_path, png_dir=None, dpi=70):
    terms = [t for t in json.load(open(spec_path)).get('terms', []) if t.strip()]
    doc = fitz.open(pdf)
    bad = []
    if any(doc.metadata.get(k) for k in ('title', 'author', 'subject', 'keywords', 'creator', 'producer')):
        bad.append(f'metadata: {doc.metadata}')
    if doc.get_xml_metadata():
        bad.append('xml metadata present')
    if doc.get_toc():
        bad.append('bookmarks present')
    if doc.embfile_count():
        bad.append('attached files present')
    for i, page in enumerate(doc):
        text = norm(page.get_text())
        for t in terms:
            if norm(t) in text:
                bad.append(f'page {i}: term still in text: {t!r}')
        if list(page.annots()):
            bad.append(f'page {i}: annotations present')
        if page.get_links():
            bad.append(f'page {i}: links present')
        if png_dir:
            os.makedirs(png_dir, exist_ok=True)
            page.get_pixmap(dpi=int(dpi)).save(f'{png_dir}/p{i + 1:03d}.png')
    print(f"{pdf}: pages {len(doc)}, terms checked {len(terms)}, problems {len(bad)}")
    for b in bad:
        print('  ' + b)
    return len(bad)


if __name__ == '__main__':
    sys.exit(1 if run(*sys.argv[1:]) else 0)
