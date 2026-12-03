# Waste width

**Status:** in-progress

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

## Summary

`waste_width` returns twice the distance from an
interior place to the nearest path element, or 0 when
the path's own fill rule leaves the place outside. That
matches the largest circle on a simple outline, an
even-odd hole, and the reflex corner. It does not match
when an element has waste on both sides. The named tests
pass and do not build that element.

## Context worth keeping

The square, the long rectangle, the off-center place,
the boundary, and the outside place hold. The reflex
place returns `sqrt(2)`, not the miter diameter `1`.
The even-odd ring is 0 in the hole and 2 in the band. A
dipped cubic matches a dense sample within about `6e-9`.
`addEllipse` radius 10 is within `1e-8` of diameter 20
at the center. Each element calls `progress.check` once.
Cancel after the first check raises `WeedCancelled` and
returns no diameter. The path is closed: `closeSubpath`
writes the last edge, and an open subpath's painted join
is not walked. The pass is `cr-01.md`.

## Result

Defect in `src/weedlib/waste_width.py`. An element with
waste on both sides is still measured, so the diameter
is smaller than the largest circle centered there.

Outer rect `(0, 0, 20, 10)`, inner rect `(6, 3, 8, 4)`,
`Qt.WindingFill`. `(10, 5)` returns `4` and `(5, 5)`
returns `2`. Both sides of the inner edge are inside.
The largest diameter at either place is `10`. A circle
of radius `4.9` fits.

Outer rect `(0, 0, 30, 20)`, `addEllipse(10, 5, 10, 10)`,
same winding fill. `(15, 10)` returns `10` and the
largest diameter is `20`. `(9, 10)` returns `2` and the
largest diameter is `18`. Even-odd makes that ellipse a
hole, so `(15, 10)` is `0` and `(9, 10)` is `2`. The band
number does not change when the rule stops making a hole.

Default even-odd square `(0, 0, 10, 10)` with a line
`(5, 2)` to `(5, 8)` and back: `(6, 5)` returns `2`. The
largest diameter is `8`.

Remedy: keep a foot only when one side is inside and the
other is not, under the path's own fill rule. Test the
foot, so a partially covered edge still counts where it
bounds the waste. Do not `simplified()` or polygonize.
The even-odd ring, the reflex place, and the square
checks stay as they are.

`python3 -m pytest tests/test_svg_paths.py
tests/test_waste_width.py`: 16 passed in 0.06s. The
waste-width file is 9 passed. Qt loaded. Nothing
skipped. No Inkscape.
