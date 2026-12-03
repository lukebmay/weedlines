# Waste width

**Status:** done

## Goal

The library reports the width of waste at a place.
The report is a diameter. It is not a path.

## Do

Add `waste_width(waste, place)` in
`src/weedlib/waste_width.py`. `waste` is a closed
`QPainterPath` in user units. `place` is an `(x, y)`
in those units. The return is the diameter at that
place, a number.

The measure is the accepted block in
[`agents/architecture/algorithms.md`](../../../../../architecture/algorithms.md).
Do not implement the deprecated block. The medial
axis is the word in
[`agents/architecture/glossary.md`](../../../../../architecture/glossary.md).
A straight skeleton is not this measure. Do not
report the radius of a different place. Do not emit
the axis or any weed line.

A long computation calls `progress.check` during the
work, as
[`agents/architecture/runtime.md`](../../../../../architecture/runtime.md)
requires under Progress. Use the hook that already
exists. Do not edit `src/weedlib/progress.py`. A
check is not a cut.

Do not call the measure from frame, grid,
island-hop, or the surround. Do not edit
`src/weedlib/solvers/`, `src/weedlib/surround/`,
`src/weedlib/piece_border.py`,
`src/weedlib/svg_paths.py`, the window, or `docs/`.
Do not name the smoothness formula. Do not add a
length the person sets. Do not start sheet
reduction, joins, ring opening, smoothing, or
conquer.

This stage has no caller outside the module. Do not
export it from `src/weedlib/__init__.py`. Leave that
file's sentence in the index as it is.

Add one sentence to `src/weedlib/README.md`:
`waste_width.py` reports the width of waste at a
place. Do not edit the other entries.

This task owns `tests/README.md`. The elliptical-arc
task does not edit it. Add these two sentences:

- `test_waste_width.py` Width of waste at a place.
- `test_svg_paths.py` Elliptical arcs become cubics
  that follow the arc.

Tests go in `tests/test_waste_width.py`. No
Inkscape. Skip when Qt cannot load.

## Checks

- The center of a square reports the side length.
  The center of a long rectangle reports the short
  side, not the long side.
- A point on the boundary reports zero.
- A place in the rectangle that is not the center
  reports twice the distance from that place to the
  boundary. It does not report the center's
  diameter.
- Beside a reflex vertex, the diameter is twice the
  Euclidean distance to the boundary. A miter depth
  from a straight skeleton is not that number.
- The return is a number. The result has no path
  and no axis.
- On a waste outline with many sides,
  `progress.check` runs more than once before the
  function returns. A cancel hook that turns true
  after the first check raises `WeedCancelled` and
  does not return a diameter.
- `pytest tests/test_waste_width.py` passes without
  Inkscape.
- `src/weedlib/README.md` gains only the sentence
  above. `tests/README.md` gains the two sentences
  above. `__init__.py`, the solvers, and the
  surround are unchanged.

## Note

`waste_width(waste, place)` in `src/weedlib/waste_width.py`
returns twice the Euclidean distance from that place to
the nearest boundary. A straight side uses the segment,
so a foot that falls past the end uses the endpoint, not
the infinite edge line. A cubic is split until its
controls lie within 1e-8 of the chord, then measured the
same way. Each side calls the existing `progress.check`.
A cancel that is true on a later check raises
`WeedCancelled` from that hook. This function does not
catch it, and it does not return a diameter. No solver,
surround, or piece border calls it. `__init__.py` does
not export it.

Why: the diameter at a place is the largest circle
centered there. The center of a square is the side. The
center of a long rectangle is the short side. A place
that is not the center does not report the center's
diameter. Beside a reflex vertex the straight-skeleton
miter is the perpendicular offset to the edge lines,
and that is a different number. The axis is not a result.

Checked with `python3 -m pytest tests/test_waste_width.py`:
7 passed in 0.05s. No Inkscape. Qt loaded. A shell sample
of `addEllipse` radius 10 reported a center diameter
within 1e-8 of 20. That sample is not in the pytest file.
`src/weedlib/README.md` gained only the waste_width
sentence. `tests/README.md` gained the two named
sentences. `__init__.py`, the solvers, and the surround
were not edited.

A place the path's own fill rule leaves outside the
waste now returns 0. `contains` uses the rule already
on the path. This function does not set one. A point
outside the square is 0. An even-odd ring is 0 in the
hole. A point in the band still returns twice the
Euclidean distance to the nearest boundary, which is
the hole edge there, not the outer side. A boundary
point stays 0 because that distance is 0.

Checked again with `python3 -m pytest tests/test_waste_width.py`:
9 passed in 0.06s. No Inkscape. Qt loaded.

A foot counts only when one side of the element is
inside the waste and the other side is not. The path's
own fill rule decides each side. An element with waste
on both sides stays out of the diameter. A partially
covered edge is still walked, and the part that bounds
the waste still counts. The stored elements are measured
as they are. The even-odd ring, the reflex place, and
the square keep the same diameters.

Checked again with `python3 -m pytest tests/test_waste_width.py`:
12 passed in 2.34s. No Inkscape. Qt loaded.

A long edge whose nearest foot is not a boundary is no
longer stepped by `1e-4`. Each side is a thin strip under
the path's own fill rule. A uniform strip adds no foot.
A mixed strip is split until the separating foot is the
same point as before. `progress.check` runs on that walk.
Outer rect `(0, 0, 2000, 100)`, inner rect
`(100, 40, 1000, 20)`, winding fill, place `(600, 50)`:
diameter `100` in `0.000178s`, 12 checks, longest gap
`0.000033s`. A cancel on that length-1000 edge's second
check raises `WeedCancelled` before the walk finishes
and returns no diameter.

Checked again with `python3 -m pytest tests/test_waste_width.py`:
13 passed in 2.72s. No Inkscape. Qt loaded.

## Summary

A foot counts only when one side is inside and the other
is not. An interior edge is classified by side strips,
and each span calls `progress.check` before that work.
The length-1000 winding inner edge returns `100` in
`0.000172s`. Twelve checks, longest gap `0.000030s`. A
cancel on that edge's second check raises `WeedCancelled`
and returns no diameter.

## Context worth keeping

The square center is `10`, the long rectangle is `6`, and
the off-center place is `2`. Boundary and outside are `0`.
The even-odd ring is `0` in the hole and `2` in the band.
The reflex place is `sqrt(2)`. Winding inner rect:
`(10, 5)` and `(5, 5)` are `10`. Winding ellipse:
`(15, 10)` is `20` and `(9, 10)` is `18`. Even-odd makes
that ellipse a hole: `0` and `2`. The retraced spur is `8`
at `(6, 5)`. Winding union of `(0, 0, 10, 10)` and
`(8, 2, 6, 6)`: `(9, 5)` is `2 * sqrt(10)` and `(9, 1)`
is `2`. The path is closed. No path or axis is returned.
Solvers, the surround, and `progress.py` are untouched.
The passes are `cr-01.md`, `cr-02.md`, and `cr-03.md`.

## Result

No defect. Winding fill, outer `addRect(0, 0, 2000, 100)`,
inner rect `(100, 40)` to `(1100, 60)`, place `(600, 50)`,
returns `100` in `0.000172s`. Twelve checks. The longest
gap is `0.000030s`. Check 6 is `_search_span` on the edge
`(100, 40)` to `(1100, 40)`, that edge's second check. A
cancel that is true on check 6 raises `WeedCancelled`
before the span is classified. The function returns no
diameter. The earlier diameters stay as listed above.

`python3 -m pytest tests/test_svg_paths.py
tests/test_waste_width.py`: 20 passed in 2.73s. The
waste-width file is 13 passed. Qt loaded (PyQt5). Nothing
skipped. No Inkscape.
