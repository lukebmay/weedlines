# -*- coding: utf-8 -*-
"""Width of waste at a place. No Inkscape."""
from __future__ import division

import math

import pytest

try:
    from weedlib.qt import QPainterPath, Qt
except ImportError:
    pytest.skip('Qt cannot load', allow_module_level=True)

import weedlib.waste_width as waste_width_mod
from weedlib import progress
from weedlib.progress import WeedCancelled
from weedlib.waste_width import waste_width


def _rect(width, height):
    path = QPainterPath()
    path.addRect(0, 0, width, height)
    return path


def _reflex_l():
    path = QPainterPath()
    path.moveTo(0, 0)
    path.lineTo(6, 0)
    path.lineTo(6, 2)
    path.lineTo(2, 2)
    path.lineTo(2, 5)
    path.lineTo(0, 5)
    path.closeSubpath()
    return path


def _even_odd_ring():
    path = QPainterPath()
    path.setFillRule(Qt.OddEvenFill)
    path.addRect(0, 0, 20, 10)
    path.addRect(6, 3, 8, 4)
    return path


def _split_square(side, splits):
    points = []
    for index in range(splits):
        points.append((side * index / splits, 0.0))
    for index in range(splits):
        points.append((side, side * index / splits))
    for index in range(splits):
        points.append((side * (splits - index) / splits, side))
    for index in range(splits):
        points.append((0.0, side * (splits - index) / splits))
    path = QPainterPath()
    path.moveTo(points[0][0], points[0][1])
    for point in points[1:]:
        path.lineTo(point[0], point[1])
    path.closeSubpath()
    return path


def test_square_center_is_the_side_length():
    got = waste_width(_rect(10, 10), (5, 5))
    assert type(got) is float
    assert got == pytest.approx(10.0)


def test_long_rectangle_center_is_the_short_side():
    got = waste_width(_rect(20, 6), (10, 3))
    assert got == pytest.approx(6.0)
    assert abs(got - 20.0) > 1.0


def test_boundary_point_is_zero():
    got = waste_width(_rect(20, 6), (10, 0))
    assert got == pytest.approx(0.0, abs=1e-9)


def test_point_outside_the_square_is_zero():
    got = waste_width(_rect(10, 10), (-1, 5))
    assert got == pytest.approx(0.0, abs=1e-9)


def test_even_odd_hole_is_zero_and_the_band_is_local():
    ring = _even_odd_ring()
    assert waste_width(ring, (10, 5)) == pytest.approx(0.0, abs=1e-9)
    # Nearest boundary is the hole edge, one unit to the right.
    got = waste_width(ring, (5, 5))
    assert got == pytest.approx(2.0)
    assert abs(got - 10.0) > 1.0


def test_winding_inner_rect_is_not_a_wall():
    path = QPainterPath()
    path.setFillRule(Qt.WindingFill)
    path.addRect(0, 0, 20, 10)
    path.addRect(6, 3, 8, 4)
    assert waste_width(path, (10, 5)) == pytest.approx(10.0)
    assert waste_width(path, (5, 5)) == pytest.approx(10.0)


def test_winding_ellipse_is_not_a_wall_and_even_odd_is_a_hole():
    def make(rule):
        path = QPainterPath()
        path.setFillRule(rule)
        path.addRect(0, 0, 30, 20)
        path.addEllipse(10, 5, 10, 10)
        return path

    winding = make(Qt.WindingFill)
    assert waste_width(winding, (15, 10)) == pytest.approx(20.0)
    assert waste_width(winding, (9, 10)) == pytest.approx(18.0)
    even = make(Qt.OddEvenFill)
    assert waste_width(even, (15, 10)) == pytest.approx(0.0, abs=1e-9)
    assert waste_width(even, (9, 10)) == pytest.approx(2.0)


def test_line_there_and_back_is_not_a_wall():
    path = QPainterPath()
    path.addRect(0, 0, 10, 10)
    path.moveTo(5, 2)
    path.lineTo(5, 8)
    path.lineTo(5, 2)
    assert waste_width(path, (6, 5)) == pytest.approx(8.0)


def test_off_center_is_twice_the_distance_there():
    got = waste_width(_rect(20, 6), (10, 1))
    assert got == pytest.approx(2.0)
    assert abs(got - 6.0) > 1.0


def test_reflex_vertex_is_euclidean_not_miter():
    # The offset to the two edge lines is 0.5, so a miter
    # diameter is 1. The nearest boundary point is the vertex.
    got = waste_width(_reflex_l(), (1.5, 1.5))
    assert got == pytest.approx(math.sqrt(2))
    assert abs(got - 1.0) > 0.2


def test_many_sides_checks_progress_more_than_once():
    progress.clear()
    calls = {'n': 0}
    original = waste_width_mod.progress.check

    def wrapped(*args, **kwargs):
        calls['n'] += 1
        return original(*args, **kwargs)

    waste_width_mod.progress.check = wrapped
    try:
        got = waste_width(_split_square(10.0, 4), (5.0, 5.0))
    finally:
        waste_width_mod.progress.check = original
        progress.clear()
    assert calls['n'] > 1
    assert got == pytest.approx(10.0)


def _long_winding_inner():
    path = QPainterPath()
    path.setFillRule(Qt.WindingFill)
    path.addRect(0, 0, 2000, 100)
    path.addRect(100, 40, 1000, 20)
    return path


def test_long_inner_edge_checks_and_cancels():
    path = _long_winding_inner()
    progress.clear()
    calls = {'n': 0}
    original = waste_width_mod.progress.check

    def wrapped(*args, **kwargs):
        calls['n'] += 1
        return original(*args, **kwargs)

    waste_width_mod.progress.check = wrapped
    try:
        got = waste_width(path, (600, 50))
    finally:
        waste_width_mod.progress.check = original
        progress.clear()
    assert got == pytest.approx(100.0)
    assert calls['n'] > 1

    # Four outer sides separate at the foot, one check each.
    # The next side is the length-1000 edge. Cancel becomes
    # true on that edge's second check.
    progress.clear()
    calls = {'n': 0}
    cancel_on = {'on': False}

    def cancel():
        return cancel_on['on']

    def wrapped_cancel(*args, **kwargs):
        calls['n'] += 1
        try:
            return original(*args, **kwargs)
        finally:
            if calls['n'] >= 5:
                cancel_on['on'] = True

    progress.install(cancel=cancel)
    waste_width_mod.progress.check = wrapped_cancel
    returned = []
    try:
        with pytest.raises(WeedCancelled):
            returned.append(waste_width(path, (600, 50)))
    finally:
        waste_width_mod.progress.check = original
        progress.clear()
    assert calls['n'] >= 6
    assert returned == []


def test_cancel_after_first_check_raises():
    progress.clear()
    calls = {'n': 0}
    cancel_on = {'on': False}
    original = waste_width_mod.progress.check

    def cancel():
        return cancel_on['on']

    def wrapped(*args, **kwargs):
        calls['n'] += 1
        try:
            return original(*args, **kwargs)
        finally:
            cancel_on['on'] = True

    progress.install(cancel=cancel)
    waste_width_mod.progress.check = wrapped
    returned = []
    try:
        with pytest.raises(WeedCancelled):
            returned.append(
                waste_width(_split_square(10.0, 4), (5.0, 5.0)))
    finally:
        waste_width_mod.progress.check = original
        progress.clear()
    assert calls['n'] >= 2
    assert returned == []
