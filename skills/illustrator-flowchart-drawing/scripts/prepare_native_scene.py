#!/usr/bin/env python3
"""Prepare native Illustrator geometry and complete area-text paragraphs (no tracing)."""
import argparse
import copy
import json
import math
from pathlib import Path

FONTS = {'regular': 'ArialMT', 'bold': 'Arial-BoldMT',
         'italic': 'Arial-ItalicMT', 'bold_italic': 'Arial-BoldItalicMT'}


def number(v, name, positive=False):
    if type(v) not in (int, float) or not math.isfinite(v) or (positive and v <= 0):
        raise ValueError(f'{name}: expected a finite {"positive " if positive else ""}number')
    return v


def color(v):
    if not isinstance(v, list) or len(v) != 3 or any(type(x) not in (int, float) or not math.isfinite(x) or not 0 <= x <= 255 for x in v):
        raise ValueError('RGB color requires three finite channels in 0..255')
    return v


def normalize(data):
    cfg = copy.deepcopy(data)
    w, h = cfg['width'], cfg['height']
    number(w, 'width', True); number(h, 'height', True)
    ids = set()
    fonts = dict(FONTS, **cfg.get('fonts', {}))
    if any(not isinstance(v, str) or not v for v in fonts.values()):
        raise ValueError('Fonts must be explicit Illustrator PostScript names')
    cfg['fonts'] = fonts
    def ident(item):
        n = item.get('name')
        if not isinstance(n, str) or not n or n in ids:
            raise ValueError('Object names must be nonempty and unique')
        ids.add(n)
    def bounds(b):
        if not isinstance(b, list) or len(b) != 4:
            raise ValueError('bounds must be [left, top, right, bottom]')
        for v in b: number(v, 'bounds')
        if not (0 <= b[0] < b[2] <= w and 0 <= b[1] < b[3] <= h):
            raise ValueError('bounds must have positive area inside the artboard')
    cfg.setdefault('elements', [])
    cfg.setdefault('labels', [])
    for item in cfg['elements']:
        ident(item)
        if item['type'] not in ('rect', 'roundrect', 'ellipse', 'path'):
            raise ValueError('Unsupported native element type')
        if item['type'] != 'path':
            bounds(item['bounds'])
            if item['type'] == 'roundrect': number(item.get('radius', 8), 'radius', True)
        else:
            if len(item['points']) < 2: raise ValueError('Path needs at least two points')
            for pt in item['points']:
                if len(pt) not in (1, 3): raise ValueError('Each path point needs an anchor or anchor + two handles')
                for xy in pt:
                    if len(xy) != 2: raise ValueError('Path coordinates require x,y')
                    for v in xy: number(v, 'path coordinate')
        for k in ('fill', 'stroke'):
            if item.get(k) is not None: color(item[k])
        number(item.get('stroke_width', 1), 'stroke_width', True)
        if item.get('arrow'):
            if item['type'] != 'path' or item.get('closed'): raise ValueError('Arrow requires an open path')
            if len(item['arrow']) != 2: raise ValueError('arrow must be [length, width]')
            for v in item['arrow']: number(v, 'arrow dimension', True)
            if item['points'][-1][0] == item['points'][-2][0]: raise ValueError('Arrow needs a nonzero final segment')
        for v in item.get('dashes', []): number(v, 'dash', True)
    for item in cfg['labels']:
        ident(item); bounds(item['bounds'])
        if not isinstance(item.get('text'), str) or not item['text'].strip():
            raise ValueError('A label must contain a complete, nonempty paragraph')
        text = item['text'].replace('\r\n', '\n').replace('\r', '\n')
        # JSX character offsets use UTF-16. Fail clearly rather than misindex astral symbols.
        if any(ord(c) > 0xffff for c in text): raise ValueError('Non-BMP text requires explicit UTF-16 handling')
        item['text'] = text
        size = number(item.get('size', 20), 'font size', True)
        item['size'] = size
        item['leading'] = number(item.get('leading', size * 1.2), 'leading', True)
        item.setdefault('align', 'center'); item.setdefault('valign', 'center')
        if item['align'] not in ('left', 'center', 'right') or item['valign'] not in ('top', 'center'):
            raise ValueError('Unsupported text alignment')
        item['color'] = color(item.get('color', [25, 35, 43]))
        bold_lines = item.get('bold_lines', [])
        if any(type(v) is not int or not 0 <= v < len(text.split('\n')) for v in bold_lines):
            raise ValueError('bold_lines index outside paragraph')
        styles = []; line = 0
        for ch in text:
            bold = item.get('bold', False) or line in bold_lines
            key = 'bold_italic' if bold and item.get('italic') else 'bold' if bold else 'italic' if item.get('italic') else 'regular'
            styles.append([fonts[key], size, 0])
            if ch == '\n': line += 1
        seen = set()
        for run in item.get('runs', []):
            start, end = run['start'], run['end']
            if type(start) is not int or type(end) is not int or not 0 <= start < end <= len(text):
                raise ValueError('Text style run is outside the complete paragraph')
            if seen.intersection(range(start, end)): raise ValueError('Text style runs overlap')
            seen.update(range(start, end))
            if 'style' in run and run['style'] not in fonts: raise ValueError('Unknown font style')
            for i in range(start, end):
                if 'style' in run: styles[i][0] = fonts[run['style']]
                if 'size' in run: styles[i][1] = number(run['size'], 'run font size', True)
                if 'baseline_shift' in run: styles[i][2] = number(run['baseline_shift'], 'baseline_shift')
        item['styles'] = styles
    cfg['preview_scale'] = number(cfg.get('preview_scale', 100), 'preview_scale', True)
    return cfg


def prepare(manifest, job, output):
    cfg = normalize(json.loads(manifest.read_text(encoding='utf-8')))
    job, output = job.resolve(), output.resolve()
    if (output/'figure.ai').exists() or (job/'job.json').exists():
        raise ValueError('Use fresh job/output directories; existing documents are never overwritten')
    job.mkdir(parents=True, exist_ok=True); output.mkdir(parents=True, exist_ok=True)
    cfg.update(job=str(job), output=str(output))
    template = Path(__file__).with_name('native_scene.jsx').read_text(encoding='utf-8')
    for stage in ('compose', 'verify'):
        (job/(stage+'.jsx')).write_text(template.replace('__CONFIG__', json.dumps(cfg, ensure_ascii=True)).replace('__STAGE__', json.dumps(stage)), encoding='utf-8')
    (job/'job.json').write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding='utf-8')
    return cfg


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('manifest', type=Path)
    p.add_argument('--job-dir', required=True, type=Path)
    p.add_argument('--output-dir', required=True, type=Path)
    a = p.parse_args()
    c = prepare(a.manifest, a.job_dir, a.output_dir)
    print(f'Prepared {len(c["labels"])} complete area-text frames; run compose then verify in Illustrator.')
