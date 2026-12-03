# Elliptical arc

**Status:** done

## Goal

`weedlib.svg_paths` converts each elliptical arc into
cubic Béziers that follow the arc. The endpoints stay.
A quadratic stays a quadratic.

## Do

Change the `A` and `a` branch in
`src/weedlib/svg_paths.py`. The conversion is the
accepted block in
[`agents/architecture/boundary.md`](../../../../../architecture/boundary.md)
and the elliptical-arc check in
[`agents/acceptance.md`](../../../../../acceptance.md).
Do not edit those files. Do not implement the
deprecated block. A straight line between the
endpoints is not the conversion.

[`agents/architecture/paths.md`](../../../../../architecture/paths.md)
is what the walk sees after conversion. No arc atom
remains. A quadratic stays a Bézier with one control
point. `S`, `s`, `T`, and `t` already resolve to
ordinary Béziers. Do not change that resolution.

Replace the docstring and the comment that say an arc
is linearized to its endpoint. Do not add a length the
person sets. Do not name the smoothness formula.

Do not edit `src/weedlib/README.md`,
`src/weedlib/__init__.py`, or `tests/README.md`. The
waste-width task adds the `tests/README.md` sentence
for `tests/test_svg_paths.py`. Do not edit the
solvers, the surround, the piece border, the
waste-width module, the window, or `docs/`.

Update any test that expects the chord. The checks
for this conversion go in `tests/test_svg_paths.py`,
beside the other path tests. No Inkscape. Skip when
Qt cannot load.

## Checks

- An absolute `A` and a relative `a` become cubic
  Béziers. The arc's endpoints stay.
- The cubics follow the arc. On a semicircle they do
  not follow the chord: a sample at the middle of the
  curve is not the middle of the chord.
- An arc with unequal radii follows that ellipse, not
  a circle and not the chord. The large-arc flag and
  the sweep flag each select the arc they name.
- A `Q` and a `q` stay a quadratic, one control
  point. An `S` stays one cubic and a `T` stays one
  quadratic, as they do now.
- The painter path has no arc left in it, and that
  span is not one line to the endpoint.
- `pytest tests/test_svg_paths.py` passes without
  Inkscape.
- The only files this task edits are
  `src/weedlib/svg_paths.py` and
  `tests/test_svg_paths.py`. The indexes and
  `__init__.py` are unchanged.

## Note

`svg_d_to_qpainterpath` turns each `A` and `a` into cubic
Béziers. The radii are the SVG center parameterization,
scaled up when they cannot reach both ends. Each cubic
spans at most a quarter turn, and the last endpoint is
the arc's own endpoint. A zero radius stays a straight
line, the SVG degenerate, not an arc. Identical endpoints
add no segment. `Q`, `q`, `S`, `s`, `T`, and `t` are
unchanged.

Why: a line between the endpoints is the chord. A quarter
turn is short enough that the cubic follows the ellipse,
including a rotated one. Qt stores a quadratic as the
elevated cubic of that one control, so a quadratic is
still one control point. The smooth shorthands already
resolve to one ordinary Bézier.

Checked with `python3 -m pytest tests/test_svg_paths.py`:
7 passed in 0.06s. No Inkscape. Qt loaded. The only files
edited are `src/weedlib/svg_paths.py` and
`tests/test_svg_paths.py`.

## Summary

`A` and `a` become cubic Béziers on the SVG arc. The
endpoints stay. The curve is not the chord. A quadratic
stays one control point. `S` and `T` keep the resolution
they had. No defect.

## Context worth keeping

The conversion is the SVG center parameterization. Radii
scale up when they cannot reach both ends. Each cubic
spans at most a quarter turn, and the worst radial error
of that cubic is about `2.7e-4`. The chord of a quarter
circle sits about `0.29` inside. A zero radius is a
straight line. Identical endpoints add no segment. Sweep
1 through `(1, -1)` and sweep 0 through `(1, 1)` are the
two semicircles. `T` after an arc does not reflect an
earlier quadratic. The `S` and `T` branches were not
edited. The pass is `cr-01.md`.

## Result

No defect. `python3 -m pytest tests/test_svg_paths.py
tests/test_waste_width.py`: 16 passed in 0.06s.
`tests/test_svg_paths.py` is 7 passed. Qt loaded.
Nothing skipped. No Inkscape.
