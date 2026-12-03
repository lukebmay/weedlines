# -*- coding: utf-8 -*-
"""SVG path `d` ↔ QPainterPath edge conversion (mm user units).

Open weed cuts become stroked path elements (not filled faces).
Coordinates are in the same user units as the document (Inkscape
mm documents stay in mm when `viewBox` / document units match).
"""
from __future__ import division

import math
import re

from .qt import QPainterPath, QPointF, QTransform


_CMD_RE = re.compile(
    r'([MmLlHhVvCcSsQqTtAaZz])|'
    r'([+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)'
)


def _tokens(d):
    for m in _CMD_RE.finditer(d or ''):
        cmd, num = m.group(1), m.group(2)
        if cmd:
            yield cmd
        else:
            yield float(num)


def _vector_angle(ux, uy, vx, vy):
    """Signed angle from (ux, uy) to (vx, vy). The cross product sets the sign."""
    dot = ux * vx + uy * vy
    denom = math.hypot(ux, uy) * math.hypot(vx, vy)
    if denom == 0.0:
        return 0.0
    cos_a = dot / denom
    if cos_a > 1.0:
        cos_a = 1.0
    elif cos_a < -1.0:
        cos_a = -1.0
    angle = math.acos(cos_a)
    if ux * vy - uy * vx < 0.0:
        return -angle
    return angle


def _arc_cubics(x0, y0, rx, ry, rotation, large, sweep, x1, y1):
    """Cubics for one SVG elliptical arc. The endpoints stay.

    Radii follow the center parameterization. Each cubic spans at
    most a quarter turn, so the curve follows the arc.
    """
    rx = abs(rx)
    ry = abs(ry)
    phi = math.radians(rotation)
    cos_phi = math.cos(phi)
    sin_phi = math.sin(phi)
    dx = (x0 - x1) / 2.0
    dy = (y0 - y1) / 2.0
    x1p = cos_phi * dx + sin_phi * dy
    y1p = -sin_phi * dx + cos_phi * dy
    rx2 = rx * rx
    ry2 = ry * ry
    lam = (x1p * x1p) / rx2 + (y1p * y1p) / ry2
    if lam > 1.0:
        scale = math.sqrt(lam)
        rx *= scale
        ry *= scale
        rx2 = rx * rx
        ry2 = ry * ry
    num = rx2 * ry2 - rx2 * y1p * y1p - ry2 * x1p * x1p
    den = rx2 * y1p * y1p + ry2 * x1p * x1p
    if den == 0.0:
        return []
    radicand = num / den
    if radicand < 0.0:
        radicand = 0.0
    coef = math.sqrt(radicand)
    if (large != 0.0) == (sweep != 0.0):
        coef = -coef
    cxp = coef * (rx * y1p / ry)
    cyp = coef * (-ry * x1p / rx)
    cx = cos_phi * cxp - sin_phi * cyp + (x0 + x1) / 2.0
    cy = sin_phi * cxp + cos_phi * cyp + (y0 + y1) / 2.0
    theta1 = _vector_angle(
        1.0, 0.0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dtheta = _vector_angle(
        (x1p - cxp) / rx,
        (y1p - cyp) / ry,
        (-x1p - cxp) / rx,
        (-y1p - cyp) / ry,
    )
    if sweep == 0.0 and dtheta > 0.0:
        dtheta -= 2.0 * math.pi
    elif sweep != 0.0 and dtheta < 0.0:
        dtheta += 2.0 * math.pi
    quarter = math.pi / 2.0
    count = int(math.ceil(abs(dtheta) / quarter - 1e-12))
    if count < 1:
        count = 1
    delta = dtheta / count
    kappa = (4.0 / 3.0) * math.tan(delta / 4.0)

    def at(theta):
        cos_t = math.cos(theta)
        sin_t = math.sin(theta)
        return (
            cx + rx * cos_t * cos_phi - ry * sin_t * sin_phi,
            cy + rx * cos_t * sin_phi + ry * sin_t * cos_phi,
        )

    cubics = []
    for index in range(count):
        start = theta1 + index * delta
        end = start + delta
        cos0 = math.cos(start)
        sin0 = math.sin(start)
        cos1 = math.cos(end)
        sin1 = math.sin(end)
        c1 = (
            cx + rx * (cos0 - kappa * sin0) * cos_phi
            - ry * (sin0 + kappa * cos0) * sin_phi,
            cy + rx * (cos0 - kappa * sin0) * sin_phi
            + ry * (sin0 + kappa * cos0) * cos_phi,
        )
        c2 = (
            cx + rx * (cos1 + kappa * sin1) * cos_phi
            - ry * (sin1 - kappa * cos1) * sin_phi,
            cy + rx * (cos1 + kappa * sin1) * sin_phi
            + ry * (sin1 - kappa * cos1) * cos_phi,
        )
        if index == count - 1:
            end_point = (x1, y1)
        else:
            end_point = at(end)
        cubics.append((
            c1[0], c1[1], c2[0], c2[1], end_point[0], end_point[1]))
    return cubics


def svg_d_to_qpainterpath(d):
    """Parse an SVG path `d` string into a QPainterPath.

    Supports M/L/H/V/C/S/Q/T/A/Z (absolute and relative). An
    elliptical arc becomes cubic Béziers that follow the arc.
    The endpoints stay. A quadratic stays a quadratic.
    """
    path = QPainterPath()
    if not d:
        return path
    tokens = list(_tokens(d))
    i = 0
    cx = cy = 0.0
    sx = sy = 0.0
    last_cmd = ''
    x1 = y1 = 0.0  # last control for smooth curves

    def take(n):
        nonlocal i
        vals = tokens[i:i + n]
        i += n
        if len(vals) < n:
            raise ValueError('incomplete SVG path command')
        return vals

    while i < len(tokens):
        t = tokens[i]
        if not isinstance(t, str):
            # implicit repeat of last command
            if last_cmd in ('M', 'm'):
                cmd = 'L' if last_cmd == 'M' else 'l'
            else:
                cmd = last_cmd
        else:
            i += 1
            cmd = t

        if cmd == 'M':
            x, y = take(2)
            path.moveTo(x, y)
            cx, cy = x, y
            sx, sy = x, y
            last_cmd = 'M'
            while i < len(tokens) and not isinstance(tokens[i], str):
                x, y = take(2)
                path.lineTo(x, y)
                cx, cy = x, y
            continue
        if cmd == 'm':
            dx, dy = take(2)
            cx, cy = cx + dx, cy + dy
            path.moveTo(cx, cy)
            sx, sy = cx, cy
            last_cmd = 'm'
            while i < len(tokens) and not isinstance(tokens[i], str):
                dx, dy = take(2)
                cx, cy = cx + dx, cy + dy
                path.lineTo(cx, cy)
            continue
        if cmd == 'L':
            x, y = take(2)
            path.lineTo(x, y)
            cx, cy = x, y
        elif cmd == 'l':
            dx, dy = take(2)
            cx, cy = cx + dx, cy + dy
            path.lineTo(cx, cy)
        elif cmd == 'H':
            x, = take(1)
            path.lineTo(x, cy)
            cx = x
        elif cmd == 'h':
            dx, = take(1)
            cx = cx + dx
            path.lineTo(cx, cy)
        elif cmd == 'V':
            y, = take(1)
            path.lineTo(cx, y)
            cy = y
        elif cmd == 'v':
            dy, = take(1)
            cy = cy + dy
            path.lineTo(cx, cy)
        elif cmd == 'C':
            x1, y1, x2, y2, x, y = take(6)
            path.cubicTo(x1, y1, x2, y2, x, y)
            cx, cy = x, y
            x1, y1 = x2, y2
        elif cmd == 'c':
            dx1, dy1, dx2, dy2, dx, dy = take(6)
            path.cubicTo(
                cx + dx1, cy + dy1, cx + dx2, cy + dy2, cx + dx, cy + dy)
            x1, y1 = cx + dx2, cy + dy2
            cx, cy = cx + dx, cy + dy
        elif cmd == 'S':
            x2, y2, x, y = take(4)
            if last_cmd in ('C', 'c', 'S', 's'):
                rx, ry = 2 * cx - x1, 2 * cy - y1
            else:
                rx, ry = cx, cy
            path.cubicTo(rx, ry, x2, y2, x, y)
            x1, y1 = x2, y2
            cx, cy = x, y
        elif cmd == 's':
            dx2, dy2, dx, dy = take(4)
            if last_cmd in ('C', 'c', 'S', 's'):
                rx, ry = 2 * cx - x1, 2 * cy - y1
            else:
                rx, ry = cx, cy
            path.cubicTo(rx, ry, cx + dx2, cy + dy2, cx + dx, cy + dy)
            x1, y1 = cx + dx2, cy + dy2
            cx, cy = cx + dx, cy + dy
        elif cmd == 'Q':
            x1, y1, x, y = take(4)
            path.quadTo(x1, y1, x, y)
            cx, cy = x, y
        elif cmd == 'q':
            dx1, dy1, dx, dy = take(4)
            path.quadTo(cx + dx1, cy + dy1, cx + dx, cy + dy)
            x1, y1 = cx + dx1, cy + dy1
            cx, cy = cx + dx, cy + dy
        elif cmd == 'T':
            x, y = take(2)
            if last_cmd in ('Q', 'q', 'T', 't'):
                rx, ry = 2 * cx - x1, 2 * cy - y1
            else:
                rx, ry = cx, cy
            path.quadTo(rx, ry, x, y)
            x1, y1 = rx, ry
            cx, cy = x, y
        elif cmd == 't':
            dx, dy = take(2)
            if last_cmd in ('Q', 'q', 'T', 't'):
                rx, ry = 2 * cx - x1, 2 * cy - y1
            else:
                rx, ry = cx, cy
            path.quadTo(rx, ry, cx + dx, cy + dy)
            x1, y1 = rx, ry
            cx, cy = cx + dx, cy + dy
        elif cmd in ('A', 'a'):
            rx, ry, rot, large, sweep, x, y = take(7)
            if cmd == 'a':
                x, y = cx + x, cy + y
            if x != cx or y != cy:
                if rx == 0.0 or ry == 0.0:
                    path.lineTo(x, y)
                else:
                    for c1x, c1y, c2x, c2y, ex, ey in _arc_cubics(
                            cx, cy, rx, ry, rot, large, sweep, x, y):
                        path.cubicTo(c1x, c1y, c2x, c2y, ex, ey)
            cx, cy = x, y
        elif cmd in ('Z', 'z'):
            path.closeSubpath()
            cx, cy = sx, sy
        else:
            raise ValueError('unsupported SVG path command: {!r}'.format(cmd))
        last_cmd = cmd
    return path


def qpainterpath_to_svg_d(path, close_subpaths=False):
    """Serialize a QPainterPath to an SVG `d` string (absolute cmds).

    Open subpaths stay open (weed lines are open cuts). Set
    ``close_subpaths`` to force Z on each finished subpath.
    """
    if path is None or path.isEmpty():
        return ''
    MoveToElement = QPainterPath.MoveToElement
    LineToElement = QPainterPath.LineToElement
    CurveToElement = QPainterPath.CurveToElement
    CurveToDataElement = QPainterPath.CurveToDataElement

    parts = []
    params = []
    started = False
    last_move = None

    def flush_curve():
        nonlocal params
        if not params:
            return
        if len(params) == 2:
            c, e = params
            parts.append('Q {:g},{:g} {:g},{:g}'.format(
                c.x(), c.y(), e.x(), e.y()))
        elif len(params) == 3:
            c1, c2, e = params
            parts.append('C {:g},{:g} {:g},{:g} {:g},{:g}'.format(
                c1.x(), c1.y(), c2.x(), c2.y(), e.x(), e.y()))
        params = []

    n = path.elementCount()
    for i in range(n):
        e = path.elementAt(i)
        if params and e.type != CurveToDataElement:
            flush_curve()
        if e.type == MoveToElement:
            if close_subpaths and started and last_move is not None:
                parts.append('Z')
            parts.append('M {:g},{:g}'.format(e.x, e.y))
            last_move = (e.x, e.y)
            started = True
        elif e.type == LineToElement:
            parts.append('L {:g},{:g}'.format(e.x, e.y))
        elif e.type == CurveToElement:
            params = [QPointF(e.x, e.y)]
        elif e.type == CurveToDataElement:
            params.append(QPointF(e.x, e.y))
    flush_curve()
    if close_subpaths and started:
        parts.append('Z')
    return ' '.join(parts)


def keep_fill_to_svg_d(path):
    """Flatten ``design_keep_fill`` to closed SVG polygons.

    ``toSubpathPolygons`` emits same-winding outer+hole rings. Paint with
    ``fill-rule="evenodd"`` (matches Qt OddEvenFill); ``nonzero`` fills holes.
    """
    if path is None or path.isEmpty():
        return ''
    try:
        polys = path.toSubpathPolygons()
    except TypeError:
        polys = path.toSubpathPolygons(QTransform())
    parts = []
    for poly in polys:
        pts = list(poly)
        if not pts:
            continue
        parts.append('M {:.3f} {:.3f}'.format(pts[0].x(), pts[0].y()))
        for p in pts[1:]:
            parts.append('L {:.3f} {:.3f}'.format(p.x(), p.y()))
        parts.append('Z')
    return ' '.join(parts)


def weed_path_to_open_d_list(path):
    """Split weed QPainterPath into one open `d` string per subpath."""
    from .paths import split_painter_path
    out = []
    for sp in split_painter_path(path):
        d = qpainterpath_to_svg_d(sp, close_subpaths=False)
        if d:
            out.append(d)
    return out
