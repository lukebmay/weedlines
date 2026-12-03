# Waste width

**Rank:** 5

**Stage:** measure

## Goal

The library reports the width of waste at a place as
twice the distance from that place to the waste
boundary, and it can take that distance from the medial
axis. It does not emit the axis. An elliptical arc
reaches the library as cubic Béziers that follow the
arc. The surround, the joins, the sheet rule, the piece
border, and the unnamed smoothness formula stay as the
algorithms part states them. A generic cubic's algebraic
offset is not a weed line.

## Guide

- [`../../architecture/algorithms.md`](../../architecture/algorithms.md)
- [`../../architecture/paths.md`](../../architecture/paths.md)
- [`../../architecture/boundary.md`](../../architecture/boundary.md)
- [`../../architecture/glossary.md`](../../architecture/glossary.md)
- [`../../acceptance.md`](../../acceptance.md)

## Checks

- The reported diameter at a place is the largest
  circle centered there that fits in the waste. A
  square's center reports the side length. A long
  rectangle's center reports the short side. A point
  on the boundary reports zero.
- The axis is not a path in any result. This plan
  emits no weed line.
- A straight-skeleton depth is not the width. Beside
  a reflex vertex the reported diameter is twice the
  Euclidean distance to the boundary.
- An SVG elliptical arc becomes cubics through the
  arc. The endpoints stay. The result is not the
  chord. A quadratic stays a quadratic.
- The surround outline, the piece border, and the
  cuts of frame, grid, and island-hop stay as they
  are.
