# Measure

## This stage

The library gains the waste-width measure named in the
algorithms part, and it converts an elliptical arc as
the boundary part's accepted block says.

The measure lives in its own module. It is not a solver
mode and not a surround step. It reports a diameter. It
does not emit a path. A long computation checks progress
the way the runtime part requires, so a later run can
pause it. Nothing in this stage calls it from frame,
grid, island-hop, or the surround.

Arc conversion stays in `weedlib.svg_paths`. Tests that
expect the chord are updated to the cubic. The smooth
shorthands already resolve to ordinary Béziers. This
stage does not reopen them.

The directory index gains one sentence for the new
module. Shared index files are edited by one task.

## Not yet

Sheet reduction, joins, ring opening, and smoothing
stay the algorithms part. This stage does not start
them. It does not name the smoothness formula, add a
length the person sets, or change the surround outline.
