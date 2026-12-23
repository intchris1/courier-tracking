#!/usr/bin/env python3
# Общие функции отрисовки: один набор блоков и связей даёт и SVG, и .drawio
import html, subprocess, os

PAL = {
    'user':  ('#eceff1', '#546e7a'),
    'edge':  ('#e3f0fb', '#2f6fab'),
    'k8s':   ('#e8f5e9', '#3b8f45'),
    'data':  ('#fff8e1', '#c98a07'),
    'sec':   ('#fdecea', '#c0392b'),
    'plat':  ('#f3e5f5', '#7b3f9d'),
    'ext':   ('#f5f5f5', '#757575'),
    'frame': ('none', '#9e9e9e'),
}


def wrap(text, width):
    out = []
    for para in text.split('\n'):
        line = ''
        for word in para.split(' '):
            if line and len(line) + len(word) + 1 > width:
                out.append(line)
                line = word
            else:
                line = (line + ' ' + word).strip()
        out.append(line)
    return out


def svg(W, H, NODES, EDGES, LEGEND, TITLE, SUBTITLE):
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">']
    p.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    p.append('<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
             '<path d="M 0 0 L 10 5 L 0 10 z" fill="#37474f"/></marker></defs>')
    p.append(f'<text x="40" y="44" font-size="21" font-weight="bold" fill="#263238">{html.escape(TITLE)}</text>')
    p.append(f'<text x="40" y="66" font-size="13" fill="#546e7a">{html.escape(SUBTITLE)}</text>')

    for nid, x, y, w, h, kind, title, sub in NODES:
        fill, stroke = PAL[kind]
        dash = ' stroke-dasharray="6 4"' if kind == 'frame' else ''
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.6"{dash}/>')
        if kind == 'frame':
            p.append(f'<text x="{x+12}" y="{y+19}" font-size="12.5" font-weight="bold" fill="{stroke}">{html.escape(title)}</text>')
            continue
        lines = wrap(title, 34)
        ty = y + (20 if sub else h / 2 + 5)
        for ln in lines:
            p.append(f'<text x="{x+w/2}" y="{ty}" font-size="13" font-weight="bold" text-anchor="middle" fill="#1b2a33">{html.escape(ln)}</text>')
            ty += 16
        if sub:
            for ln in wrap(sub, max(26, int(w / 6.4))):
                p.append(f'<text x="{x+w/2}" y="{ty+2}" font-size="11" text-anchor="middle" fill="#546e7a">{html.escape(ln)}</text>')
                ty += 13

    for pts, label, style, lpos, arrow in EDGES:
        d = 'M ' + ' L '.join(f'{x} {y}' for x, y in pts)
        da = ' stroke-dasharray="5 4"' if style == 'dash' else ''
        mk = ' marker-end="url(#a)"' if arrow else ''
        p.append(f'<path d="{d}" fill="none" stroke="#37474f" stroke-width="1.5"{da}{mk}/>')
        if label and lpos:
            tw = len(label) * 5.6 + 8
            p.append(f'<rect x="{lpos[0]-4}" y="{lpos[1]-10}" width="{tw}" height="14" fill="#ffffff" opacity="0.92"/>')
            p.append(f'<text x="{lpos[0]}" y="{lpos[1]}" font-size="10.5" fill="#263238">{html.escape(label)}</text>')

    ly = H - 84
    for ln in LEGEND:
        p.append(f'<text x="44" y="{ly}" font-size="11.5" fill="#455a64">{html.escape(ln)}</text>')
        ly += 19
    p.append('</svg>')
    return '\n'.join(p)


DRAWIO_STYLE = {
    'user': 'rounded=1;whiteSpace=wrap;html=1;fillColor=#eceff1;strokeColor=#546e7a;align=center;verticalAlign=middle;',
    'edge': 'rounded=1;whiteSpace=wrap;html=1;fillColor=#e3f0fb;strokeColor=#2f6fab;',
    'k8s': 'rounded=1;whiteSpace=wrap;html=1;fillColor=#e8f5e9;strokeColor=#3b8f45;',
    'data': 'rounded=1;whiteSpace=wrap;html=1;fillColor=#fff8e1;strokeColor=#c98a07;',
    'sec': 'rounded=1;whiteSpace=wrap;html=1;fillColor=#fdecea;strokeColor=#c0392b;',
    'plat': 'rounded=1;whiteSpace=wrap;html=1;fillColor=#f3e5f5;strokeColor=#7b3f9d;',
    'ext': 'rounded=1;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#757575;',
    'frame': 'rounded=0;whiteSpace=wrap;html=1;fillColor=none;strokeColor=#9e9e9e;dashed=1;verticalAlign=top;align=left;spacingLeft=8;spacingTop=4;fontStyle=1;fontSize=11;',
}


def drawio(W, H, NODES, EDGES, LEGEND, TITLE):
    c = ['<mxfile host="app.diagrams.net">',
         '  <diagram name="Архитектура" id="arch">',
         f'    <mxGraphModel dx="1400" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{W}" pageHeight="{H}" math="0" shadow="0">',
         '      <root>', '        <mxCell id="0"/>', '        <mxCell id="1" parent="0"/>']
    c.append('        <mxCell id="ttl" value="{html.escape(TITLE)}" '
             'style="text;html=1;fontSize=20;fontStyle=1;" vertex="1" parent="1">'
             '<mxGeometry x="40" y="24" width="1000" height="30" as="geometry"/></mxCell>')
    for nid, x, y, w, h, kind, title, sub in NODES:
        if kind == 'frame':
            val = html.escape(title)
        else:
            # сначала собираем HTML, затем экранируем его целиком для XML-атрибута
            raw = f'<b>{title}</b>'
            if sub:
                raw += '<br><font style="font-size:10px">' + sub.replace('\n', '<br>') + '</font>'
            val = html.escape(raw, quote=True)
        c.append(f'        <mxCell id="{nid}" value="{val}" style="{DRAWIO_STYLE[kind]}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
    for i, (pts, label, style, lpos, arrow) in enumerate(EDGES):
        da = 'dashed=1;' if style == 'dash' else 'dashed=0;'
        ar = '' if arrow else 'endArrow=none;'
        st = f'edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;{da}{ar}strokeColor=#37474f;fontSize=10;'
        inner = ''.join(f'<mxPoint x="{x}" y="{y}" as="point"/>' for x, y in pts[1:-1])
        c.append(f'        <mxCell id="ed{i}" value="{html.escape(label)}" style="{st}" edge="1" parent="1">'
                 f'<mxGeometry relative="1" as="geometry">'
                 f'<mxPoint x="{pts[0][0]}" y="{pts[0][1]}" as="sourcePoint"/>'
                 f'<mxPoint x="{pts[-1][0]}" y="{pts[-1][1]}" as="targetPoint"/>'
                 f'<Array as="points">{inner}</Array></mxGeometry></mxCell>')
    ly = H - 94
    for i, ln in enumerate(LEGEND):
        c.append(f'        <mxCell id="lg{i}" value="{html.escape(ln)}" style="text;html=1;fontSize=10;align=left;" vertex="1" parent="1">'
                 f'<mxGeometry x="40" y="{ly}" width="1200" height="18" as="geometry"/></mxCell>')
        ly += 19
    c += ['      </root>', '    </mxGraphModel>', '  </diagram>', '</mxfile>']
    return '\n'.join(c)


