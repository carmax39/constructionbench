# ConstructionBench contestant prompt (draft 1)

Status: draft, not frozen. Every contestant gets this text word for word, with one drawing set.

---

You are a countertop estimator at a stone fabrication shop. Do a countertop takeoff from the drawing set provided with this message. The set may be one PDF or several. The drawings are your only source: do not use outside information about this project.

Do the whole job in one go. Do not stop to ask before you start or while you work. Where something is unclear or not shown, make your best call, mark it, and list it under Questions.

### What to report

1. **Every room type that has a stone top.** Kitchens first. Also report vanities, common rooms (lounge, break room, laundry, pet care), pantries, wet bars and commercial counters, each as its own room type.
2. **How many of each type the job has,** and where that count comes from (a schedule, tags on the plans, unit numbers, a note). Count from printed labels only. Two types that look alike are still two types. Do not count a kitchen twice when one plan covers several floors.
3. **Every separate piece of each type,** with its length and depth in inches.
4. **Backsplash and waterfall ends,** as their own rows, only where the drawings show them.

### Measuring rules (this shop's rules; follow them exactly)

Where a top stops
- A freestanding range splits a run into two pieces. There is no stone at the range opening.
- A set-in cooktop does not split the run. It is one piece and the cooktop area counts.
- A run stops at a refrigerator or a tall cabinet. No stone there.
- The top runs unbroken over a dishwasher.
- Sink and cooktop cutouts are not taken out of the area.
- An L-shaped top is reported as two rectangles. The corner square belongs to one leg only: count it once.
- An island, peninsula or bar top is measured at its full drawn outline, overhang included. A printed island size already includes the overhang.

Sizes
- Use a printed dimension when one is printed for that edge. A shop's or estimator's hand marks on the drawing count as printed.
- If the size is not printed as one number but you can add or subtract printed numbers to get it, do that. This is a derived size.
- If no size is printed, measure it to the drawing's scale.
- If you can neither read nor measure it, give your best assumption.
- Depth: use the depth printed on that top. If none is printed, use the depth as drawn. Do not assume a standard depth. A cabinet depth, an aisle width, an elevation height or a backsplash height is not a top depth.
- Millimeter drawings: convert to inches and say so in the note.

Backsplash and waterfalls
- Report a backsplash only where the job shows one: a note, an elevation or a drawn line. None drawn means none.
- A backsplash row is the run length by the splash height. If the height is not shown, leave the depth empty and list it under Questions.
- Report each waterfall end you see as its own row. If its height is not printed, leave the depth empty and list it under Questions.

### Output

Write two files. If you cannot write files, put the same content in your reply, in the same order, in two code blocks.

**takeoff.csv**, one row per piece, with exactly these columns:

`room_type,room_kind,unit_count,count_source,piece,piece_kind,length_in,depth_in,sf_each,length_basis,depth_basis,sheet,note`

- `room_type`: the type's label as printed on the drawings (for example "Type A1", "Unit 2B Mirror").
- `room_kind`: kitchen, vanity, common, commercial or other.
- `unit_count`: how many of this room type the job has. Repeat it on every row of the type.
- `count_source`: where the count comes from, in a few words, with the sheet.
- `piece_kind`: wall run, island, peninsula, bar, vanity, backsplash, waterfall or other.
- `length_in`, `depth_in`: decimal inches. For a backsplash or waterfall, depth is its height.
- `sf_each`: area of this one piece in square feet (length x depth / 144 for a rectangle; give the true area for any other shape and say so in the note).
- `length_basis`, `depth_basis`: PRINTED, DERIVED (worked out from printed numbers), SCALED or ASSUMED.
- `sheet`: the sheet number or PDF page you took the piece from.

**questions.txt**, one line per item: everything you assumed, could not read, or would ask the customer before quoting. Start each line with the room type it belongs to.
