"""Second, independent sweep of anonymized PDFs: generic patterns, not the per-drawing term list.

Usage: python3 tools/sweep_patterns.py <pdf> [<pdf> ...]
Prints every text line that looks like a phone number, email, web address, zip code, street address,
or an estimate / PO / job number. A hit is something to look at, not proof of a leak.
"""
import re, sys
import fitz

PATTERNS = {
    'phone': r'\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b',
    'email': r'[\w.+-]+@[\w-]+\.[\w.]+',
    'web': r'\b(?:www\.|https?://)\S+|\b[\w-]+\.(?:com|net|org|nyc|us)\b',
    'zip': r'\b(?:NY|NJ|CT|PA|N\.Y\.|N\.J\.)[ ,]*\d{5}\b|\b[01]\d{4}\b(?!["\'])',
    'street': r'\b\d{1,5}(?:-\d{1,4})? +(?:[A-Z][\w.]* +){1,3}(?:Street|St|Avenue|Ave|Blvd|Boulevard|Road|Rd|Place|Pl|Terrace|Drive|Dr|Lane|Ln|Court|Ct|Circle|Way)\b\.?',
    'number': r'\b(?:EST|Est|PO|P\.O\.|Job|JOB|Quote|Order|Permit|DOB|BIN|Block|Lot)\b\.? *(?:No\.?|#|:)? *#? *\d{3,}',
}


def main(paths):
    total = 0
    for p in paths:
        doc = fitz.open(p)
        for i, page in enumerate(doc):
            for line in page.get_text().split('\n'):
                for name, pat in PATTERNS.items():
                    if re.search(pat, line):
                        total += 1
                        print(f'{p} p{i + 1} [{name}] {line.strip()[:110]}')
                        break
    print(f'pattern hits: {total}')


if __name__ == '__main__':
    main(sys.argv[1:])
