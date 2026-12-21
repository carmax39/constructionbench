# ConstructionBench

An independent benchmark of how well AI models and takeoff software read construction drawings. The first trade is countertops: given a drawing set, produce a countertop takeoff.

Status: private draft. Nothing here is frozen and no results have been run.

Disclosure: ConstructionBench is run by the builder of Counterly, a countertop takeoff product.

## What is here

| Path | What it is |
|---|---|
| `prompt.md` | The instruction every contestant gets, word for word (draft 1). |
| `drawings/` | The 13 launch drawing sets, anonymized. See `drawings/README.md`. |
| `tools/anonymize.py` | Removes identifying content from a drawing PDF. |
| `tools/check_anonymized.py` | Text sweep and page renders for checking an anonymized PDF. |
| `tools/build_launch_targets.py` | Builds the target output per drawing from the converted answers. |

## What is not here

- The target output (the answers) is kept private. Contestants are graded against it; it is never published.
- The original, un-anonymized drawings.
- A scorer and a runner. Neither is built yet.

## The task in one paragraph

A contestant receives `prompt.md` and one drawing set. It returns `takeoff.csv`, one row per stone piece (room type, unit count, piece, length, depth, area, how each size was obtained, sheet), and `questions.txt`, the items it assumed or would ask before quoting. Kitchens are the headline score; vanities, common rooms, backsplash and waterfall ends are scored apart.

## Anonymizing

Project names, addresses, people, firms, logos, contact details, seals and filing numbers were removed from each drawing; sheet numbers, scales, dates, labels, counts, dimensions, schedules and notes were kept. Removed content is deleted from the file, not covered. A drawing of a real building can still be recognizable from its layout.
