# -*- coding: utf-8 -*-
"""Width of waste at a place. The result is a diameter, not a path."""
from __future__ import division

import math

from . import progress
from .qt import QPainterPath, QPointF


_FLAT = 1e-8
_PROBE = 1e-6
_END_GAP = 1e-8
_LEAF = 1e-6


def waste_width(waste, place):
    """Diameter at ``place``, or 0 when that place is not waste.

    Inside the waste it is twice the distance to the nearest
    real boundary, the largest circle centered there. A foot
    counts only when the path's own fill rule has waste on one
    side of it and not the other. A straight-skeleton miter is
    not this distance.
    """
    px = float(place[0])
    py = float(place[1])
    if not waste.contains(QPointF(px, py)):
        return 0.0
    distance = _boundary_distance(waste, px, py)
    if distance is None:
        return 0.0
    return 2.0 * distance


def _boundary_distance(waste, px, py):
    move = QPainterPath.MoveToElement
    line = QPainterPath.LineToElement
    curve = QPainterPath.CurveToElement
    data = QPainterPath.CurveToDataElement
    best = [None]
    current = None
    count = waste.elementCount()
    index = 0
    while index < count:
        element = waste.elementAt(index)
        kind = element.type
        if kind == move:
            current = (element.x, element.y)
            index += 1
            continue
        if current is None:
            index += 1
            continue
        if kind == line:
            progress.check()
            _consider_line(
                waste, px, py, current[0], current[1], element.x, element.y,
                best)
            current = (element.x, element.y)
            index += 1
            continue
        if kind == curve:
            if index + 2 >= count:
                break
            control_2 = waste.elementAt(index + 1)
            end = waste.elementAt(index + 2)
            if control_2.type != data or end.type != data:
                break
            progress.check()
            _consider_cubic(
                waste,
                px,
                py,
                current,
                (element.x, element.y),
                (control_2.x, control_2.y),
                (end.x, end.y),
                best,
            )
            current = (end.x, end.y)
            index += 3
            continue
        index += 1
    return best[0]


def _separates(waste, x, y, tx, ty):
    """True when the two sides of the tangent are not the same fill.

    Waste on both sides, or on neither, is not a boundary. The
    path's own fill rule decides each side.
    """
    length = math.hypot(tx, ty)
    if length == 0.0:
        return False
    nx = -ty / length * _PROBE
    ny = tx / length * _PROBE
    left = waste.contains(QPointF(x + nx, y + ny))
    right = waste.contains(QPointF(x - nx, y - ny))
    return bool(left) != bool(right)


def _consider_line(waste, px, py, ax, ay, bx, by, best):
    dist = _line_boundary_distance(waste, px, py, ax, ay, bx, by)
    if dist is None:
        return
    if best[0] is None or dist < best[0]:
        best[0] = dist


def _line_boundary_distance(waste, px, py, ax, ay, bx, by):
    dx = bx - ax
    dy = by - ay
    length = math.hypot(dx, dy)
    if length == 0.0:
        return None
    _fx, _fy, t, dist = _segment_foot(px, py, ax, ay, bx, by)
    if _separates(waste, ax + t * dx, ay + t * dy, dx, dy):
        return dist
    best = [None]
    _search_span(
        waste, px, py, ax, ay, dx, dy, length, 0.0, 1.0, t, best)
    return best[0]


def _search_span(waste, px, py, ax, ay, dx, dy, length, t0, t1, t_foot, best):
    progress.check()
    if best[0] is not None and _span_min_distance(
            px, py, ax, ay, dx, dy, t0, t1) >= best[0]:
        return
    if (t1 - t0) * length <= _LEAF:
        _leaf_span(
            waste, px, py, ax, ay, dx, dy, t0, t1, t_foot, best)
        return
    kind = _span_kind(waste, ax, ay, dx, dy, length, t0, t1)
    if kind == 'none':
        _consider_ends(
            waste, px, py, ax, ay, dx, dy, t0, t1, best)
        return
    if kind == 'sep':
        t_hit = _clamp(t_foot, t0, t1)
        if _separates_at(waste, ax, ay, dx, dy, t_hit):
            _consider_t(px, py, ax, ay, dx, dy, t_hit, best)
            return
    mid = 0.5 * (t0 + t1)
    if t_foot <= mid:
        _search_span(
            waste, px, py, ax, ay, dx, dy, length, t0, mid, t_foot, best)
        _search_span(
            waste, px, py, ax, ay, dx, dy, length, mid, t1, t_foot, best)
    else:
        _search_span(
            waste, px, py, ax, ay, dx, dy, length, mid, t1, t_foot, best)
        _search_span(
            waste, px, py, ax, ay, dx, dy, length, t0, mid, t_foot, best)


def _span_kind(waste, ax, ay, dx, dy, length, t0, t1):
    """``none``, ``sep``, or ``mixed`` for the open span.

    The strip stops short of each end. A strip that includes
    the corner vertex meets the next edge and looks mixed.
    """
    gap = _END_GAP / length
    if (t1 - t0) <= 2.0 * gap:
        return 'mixed'
    a = t0 + gap
    b = t1 - gap
    pax = ax + a * dx
    pay = ay + a * dy
    pbx = ax + b * dx
    pby = ay + b * dy
    nx = -dy / length
    ny = dx / length
    left = _side_region(waste, pax, pay, pbx, pby, nx, ny)
    right = _side_region(waste, pax, pay, pbx, pby, -nx, -ny)
    if left == 'mixed' or right == 'mixed':
        return 'mixed'
    if left != right:
        return 'sep'
    return 'none'


def _side_region(waste, ax, ay, bx, by, nx, ny):
    strip = _side_strip(ax, ay, bx, by, nx, ny, _PROBE * 0.5, _PROBE)
    if waste.contains(strip):
        return 'in'
    if not waste.intersects(strip):
        return 'out'
    return 'mixed'


def _side_strip(ax, ay, bx, by, nx, ny, near, far):
    path = QPainterPath()
    path.moveTo(ax + nx * near, ay + ny * near)
    path.lineTo(bx + nx * near, by + ny * near)
    path.lineTo(bx + nx * far, by + ny * far)
    path.lineTo(ax + nx * far, ay + ny * far)
    path.closeSubpath()
    return path


def _leaf_span(waste, px, py, ax, ay, dx, dy, t0, t1, t_foot, best):
    samples = (t0, t1, 0.5 * (t0 + t1), _clamp(t_foot, t0, t1))
    hits = [
        sample for sample in samples
        if _separates_at(waste, ax, ay, dx, dy, sample)]
    if not hits:
        return
    hits.sort(key=lambda sample: abs(sample - t_foot))
    near = hits[0]
    other = t0 if abs(t0 - t_foot) <= abs(t1 - t_foot) else t1
    if not _separates_at(waste, ax, ay, dx, dy, other):
        near = _refine_transition(waste, ax, ay, dx, dy, other, near)
    _consider_t(px, py, ax, ay, dx, dy, near, best)


def _consider_ends(waste, px, py, ax, ay, dx, dy, t0, t1, best):
    for t_end in (t0, t1):
        if _separates_at(waste, ax, ay, dx, dy, t_end):
            _consider_t(px, py, ax, ay, dx, dy, t_end, best)


def _separates_at(waste, ax, ay, dx, dy, t):
    return _separates(waste, ax + t * dx, ay + t * dy, dx, dy)


def _consider_t(px, py, ax, ay, dx, dy, t, best):
    if t < 0.0 or t > 1.0:
        return
    dist = math.hypot(px - (ax + t * dx), py - (ay + t * dy))
    if best[0] is None or dist < best[0]:
        best[0] = dist


def _span_min_distance(px, py, ax, ay, dx, dy, t0, t1):
    length2 = dx * dx + dy * dy
    if length2 == 0.0:
        return math.hypot(px - ax, py - ay)
    t = ((px - ax) * dx + (py - ay) * dy) / length2
    t = _clamp(t, t0, t1)
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def _clamp(value, low, high):
    if value < low:
        return low
    if value > high:
        return high
    return value


def _refine_transition(waste, ax, ay, dx, dy, not_sep, sep):
    lo = not_sep
    hi = sep
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if _separates(waste, ax + mid * dx, ay + mid * dy, dx, dy):
            hi = mid
        else:
            lo = mid
    return hi


def _segment_foot(px, py, ax, ay, bx, by):
    dx = bx - ax
    dy = by - ay
    length2 = dx * dx + dy * dy
    if length2 == 0.0:
        return ax, ay, 0.0, math.hypot(px - ax, py - ay)
    t = ((px - ax) * dx + (py - ay) * dy) / length2
    if t < 0.0:
        t = 0.0
    elif t > 1.0:
        t = 1.0
    fx = ax + t * dx
    fy = ay + t * dy
    return fx, fy, t, math.hypot(px - fx, py - fy)


def _segment_distance(px, py, ax, ay, bx, by):
    dx = bx - ax
    dy = by - ay
    length2 = dx * dx + dy * dy
    if length2 == 0.0:
        return math.hypot(px - ax, py - ay)
    t = ((px - ax) * dx + (py - ay) * dy) / length2
    if t < 0.0:
        t = 0.0
    elif t > 1.0:
        t = 1.0
    # Off the segment, the nearest point is the endpoint.
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def _consider_cubic(waste, px, py, p0, p1, p2, p3, best):
    _cubic_boundary(waste, px, py, p0, p1, p2, p3, best, 0)


def _cubic_boundary(waste, px, py, p0, p1, p2, p3, best, depth):
    if best[0] is not None and _bbox_distance(
            px, py, (p0, p1, p2, p3)) >= best[0]:
        return
    if depth >= 24 or _cubic_flat(p0, p1, p2, p3):
        _consider_line(waste, px, py, p0[0], p0[1], p3[0], p3[1], best)
        return
    left, right = _split_cubic(p0, p1, p2, p3)
    _cubic_boundary(
        waste, px, py, left[0], left[1], left[2], left[3], best, depth + 1)
    _cubic_boundary(
        waste, px, py, right[0], right[1], right[2], right[3], best,
        depth + 1)


def _cubic_flat(p0, p1, p2, p3):
    if _segment_distance(p1[0], p1[1], p0[0], p0[1], p3[0], p3[1]) > _FLAT:
        return False
    return _segment_distance(
        p2[0], p2[1], p0[0], p0[1], p3[0], p3[1]) <= _FLAT


def _split_cubic(p0, p1, p2, p3):
    def mid(a, b):
        return ((a[0] + b[0]) * 0.5, (a[1] + b[1]) * 0.5)

    a = mid(p0, p1)
    b = mid(p1, p2)
    c = mid(p2, p3)
    d = mid(a, b)
    e = mid(b, c)
    f = mid(d, e)
    return (p0, a, d, f), (f, e, c, p3)


def _bbox_distance(px, py, points):
    min_x = min(point[0] for point in points)
    max_x = max(point[0] for point in points)
    min_y = min(point[1] for point in points)
    max_y = max(point[1] for point in points)
    if px < min_x:
        dx = min_x - px
    elif px > max_x:
        dx = px - max_x
    else:
        dx = 0.0
    if py < min_y:
        dy = min_y - py
    elif py > max_y:
        dy = py - max_y
    else:
        dy = 0.0
    return math.hypot(dx, dy)
