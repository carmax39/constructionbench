"""Build the launch target output, one folder per benchmark id, from the converted sources of truth.

Usage: python3 tools/build_launch_targets.py private/id-map.csv expected-output expected-output/launch

One change is made to the converted rows (owner ruling 2026-12-20: "choose the depths based on the
sources of truth"): on a countertop piece where the source gives a main depth and an alternate depth,
the main depth is the answer. The alternate depth is dropped, and the row counts as settled when no
other alternate remains. Backsplash heights and length alternates are left as the source has them.
"""
import csv, os, sys

TOPS = {'wall run', 'island', 'peninsula', 'bar', 'vanity'}


def main(id_map, src_root, out_root):
    for m in csv.DictReader(open(id_map)):
        rows = list(csv.DictReader(open(f"{src_root}/{m['source_folder']}/takeoff.csv")))
        before = sum(r['settled'] == 'no' for r in rows)
        chosen = 0
        for r in rows:
            if r['piece_kind'] in TOPS and r['alt_depth_in']:
                r['alt_depth_in'] = ''
                chosen += 1
                if not r['alt_length_in']:
                    r['alt_sf'] = ''
                    r['settled'] = 'yes'
        out = f"{out_root}/{m['id']}"
        os.makedirs(out, exist_ok=True)
        with open(f'{out}/takeoff.csv', 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        after = sum(r['settled'] == 'no' for r in rows)
        print(f"{m['id']}: rows {len(rows)}, depths chosen {chosen}, unsettled {before} -> {after}")


if __name__ == '__main__':
    main(*sys.argv[1:4])
