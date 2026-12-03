# -*- coding: utf-8 -*-
"""Elliptical arcs become cubics that follow the arc. No Inkscape."""
from __future__ import division

import math
import re

import pytest

try:
    from weedlib.qt import QPainterPath  # noqa: F401
except ImportError:
    pytest.skip('Qt cannot load', allow_module_level=True)

from weedlib.svg_paths import qpainterpath_to_svg_d, svg_d_to_qpainterpath


def _segments(path):
    move = path.MoveToElement
    line = path.LineToElement
    curve = path.CurveToElement
    current = None
    segments = []
    index = 0
    count = path.elementCount()
    while index < count:
        element = path.elementAt(index)
        if element.type == move:
            current = (element.x, element.y)
            index += 1
            continue
        if element.type == line:
            segments.append(('L', current, (element.x, element.y)))
            current = (element.x, element.y)
            index += 1
            continue
        if element.type == curve:
            control_1 = (element.x, element.y)
            control_2 = path.elementAt(index + 1)
            end = path.elementAt(index + 2)
            segments.append((
                'C',
                current,
                control_1,
                (control_2.x, control_2.y),
                (end.x, end.y),
            ))
            current = (end.x, end.y)
            index += 3
            continue
        index += 1
    return segments


def _curves(d):
    return [
        segment for segment in _segments(svg_d_to_qpainterpath(d))
        if segment[0] == 'C'
    ]


def _bezier(p0, p1, p2, p3, t):
    u = 1.0 - t
    return (
        u ** 3 * p0[0] + 3 * u ** 2 * t * p1[0]
        + 3 * u * t ** 2 * p2[0] + t ** 3 * p3[0],
        u ** 3 * p0[1] + 3 * u ** 2 * t * p1[1]
        + 3 * u * t ** 2 * p2[1] + t ** 3 * p3[1],
    )


def _at(curves, t):
    count = len(curves)
    position = t * count
    index = min(int(position), count - 1)
    local = position - index
    if t == 1.0:
        index = count - 1
        local = 1.0
    _kind, p0, p1, p2, p3 = curves[index]
    return _bezier(p0, p1, p2, p3, local)


def _quadratic_controls(curve):
    _kind, p0, c1, c2, p3 = curve
    first = (
        (3.0 * c1[0] - p0[0]) / 2.0,
        (3.0 * c1[1] - p0[1]) / 2.0,
    )
    second = (
        (3.0 * c2[0] - p3[0]) / 2.0,
        (3.0 * c2[1] - p3[1]) / 2.0,
    )
    return first, second


def test_absolute_and_relative_arcs_keep_their_endpoints():
    absolute = _curves('M 5,7 A 1,1 0 0 1 7,7')
    relative = _curves('M 5,7 a 1,1 0 0 1 2,0')
    assert absolute and relative
    assert absolute[0][1] == pytest.approx((5.0, 7.0), abs=1e-9)
    assert absolute[-1][-1] == pytest.approx((7.0, 7.0), abs=1e-9)
    assert relative[0][1] == pytest.approx((5.0, 7.0), abs=1e-9)
    assert relative[-1][-1] == pytest.approx((7.0, 7.0), abs=1e-9)
    assert len(absolute) == len(relative)
    for left, right in zip(absolute, relative):
        assert left[0] == 'C' and right[0] == 'C'
        for point, other in zip(left[1:], right[1:]):
            assert point == pytest.approx(other, abs=1e-9)


def test_semicircle_follows_the_arc_not_the_chord():
    curves = _curves('M 0,0 A 1,1 0 0 1 2,0')
    assert len(curves) >= 2
    mid = _at(curves, 0.5)
    assert mid == pytest.approx((1.0, -1.0), abs=1e-6)
    assert math.hypot(mid[0] - 1.0, mid[1] - 0.0) > 0.5
    quarter = _at(curves, 0.25)
    assert quarter == pytest.approx(
        (1.0 - math.sqrt(2) / 2.0, -math.sqrt(2) / 2.0), abs=1e-6)


def test_unequal_radii_follow_the_ellipse():
    curves = _curves('M -2,0 A 2,1 0 0 1 2,0')
    mid = _at(curves, 0.5)
    assert mid == pytest.approx((0.0, -1.0), abs=1e-6)
    assert math.hypot(mid[0], mid[1] + 2.0) > 0.5
    assert math.hypot(mid[0], mid[1]) > 0.5
    assert _at(curves, 0.25) == pytest.approx(
        (-math.sqrt(2), -math.sqrt(2) / 2.0), abs=1e-6)

    rotated = _curves('M 0,-2 A 2,1 90 0 1 0,2')
    rotated_mid = _at(rotated, 0.5)
    assert rotated_mid == pytest.approx((1.0, 0.0), abs=1e-6)
    assert math.hypot(rotated_mid[0], rotated_mid[1]) > 0.5


def test_large_arc_and_sweep_flags_select_the_named_arc():
    root = math.sqrt(2) / 2.0
    expected = {
        (0, 1): (root, root),
        (0, 0): (1.0 - root, 1.0 - root),
        (1, 1): (1.0 + root, 1.0 + root),
        (1, 0): (-root, -root),
    }
    mids = []
    for large, sweep in ((0, 1), (0, 0), (1, 1), (1, 0)):
        curves = _curves(
            'M 1,0 A 1,1 0 {} {} 0,1'.format(large, sweep))
        assert curves[0][1] == pytest.approx((1.0, 0.0), abs=1e-9)
        assert curves[-1][-1] == pytest.approx((0.0, 1.0), abs=1e-9)
        if large:
            assert len(curves) > 1
        else:
            assert len(curves) == 1
        mid = _at(curves, 0.5)
        assert mid == pytest.approx(expected[(large, sweep)], abs=1e-6)
        mids.append(mid)
    for index, point in enumerate(mids):
        for other in mids[index + 1:]:
            gap = math.hypot(point[0] - other[0], point[1] - other[1])
            assert gap > 0.2


def test_quadratic_stays_one_control_point():
    samples = (
        ('M 0,0 Q 1,2 3,0', (1.0, 2.0), (3.0, 0.0)),
        ('M 0,0 q 1,2 3,0', (1.0, 2.0), (3.0, 0.0)),
    )
    for d, control, end in samples:
        curves = _curves(d)
        assert len(curves) == 1
        first, second = _quadratic_controls(curves[0])
        assert first == pytest.approx(second, abs=1e-9)
        assert first == pytest.approx(control, abs=1e-9)
        assert curves[0][1] == pytest.approx((0.0, 0.0), abs=1e-9)
        assert curves[0][-1] == pytest.approx(end, abs=1e-9)


def test_smooth_shorthand_stays_one_bezier():
    curves = _curves('M 0,0 C 0,1 1,1 1,0 S 2,-1 2,0')
    assert len(curves) == 2
    _kind, start, c1, c2, end = curves[1]
    assert start == pytest.approx((1.0, 0.0), abs=1e-9)
    assert c1 == pytest.approx((1.0, -1.0), abs=1e-9)
    assert c2 == pytest.approx((2.0, -1.0), abs=1e-9)
    assert end == pytest.approx((2.0, 0.0), abs=1e-9)
    first, second = _quadratic_controls(curves[1])
    assert math.hypot(first[0] - second[0], first[1] - second[1]) > 0.5

    curves = _curves('M 0,0 Q 1,2 2,0 T 4,0')
    assert len(curves) == 2
    first, second = _quadratic_controls(curves[1])
    assert first == pytest.approx(second, abs=1e-9)
    assert first == pytest.approx((3.0, -2.0), abs=1e-9)
    assert curves[1][-1] == pytest.approx((4.0, 0.0), abs=1e-9)


def test_arc_span_is_cubics_not_a_line_to_the_endpoint():
    path = svg_d_to_qpainterpath('M 0,0 L 1,0 A 1,1 0 0 1 2,1 L 3,1')
    segments = _segments(path)
    assert [segment[0] for segment in segments] == ['L', 'C', 'L']
    assert segments[1][1] == pytest.approx((1.0, 0.0), abs=1e-9)
    assert segments[1][-1] == pytest.approx((2.0, 1.0), abs=1e-9)
    allowed = {
        path.MoveToElement,
        path.LineToElement,
        path.CurveToElement,
        path.CurveToDataElement,
    }
    kinds = {path.elementAt(i).type for i in range(path.elementCount())}
    assert kinds <= allowed
    commands = re.findall(r'[A-Za-z]', qpainterpath_to_svg_d(path))
    assert 'A' not in commands
    assert 'a' not in commands
