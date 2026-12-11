"""Build AAM_PRESENTATION.pptx and SLIDES.md from slides.json.

Run from the repo root:  python presentation/build_deck.py
Needs python-pptx and Pillow (tools/submission_requirements.txt).
Export the PDF afterwards with LibreOffice:
  soffice --headless --convert-to pdf --outdir presentation presentation/AAM_PRESENTATION.pptx
"""
import json
import math
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / 'presentation'
FONT = 'Arial'  # ponytail: IBM Plex Sans is not on the lab PCs, Arial renders the same everywhere
NAVY, INK, MUTED, TINT, LINE = '1D3F73', '1F2937', '5B6573', 'EEF2F8', 'D5DCE6'
W, H = 13.333, 7.5
SPEAKERS = {
    'S1': ('Lucky Dhawan', 'S1 Requirements & Analysis'),
    'S2': ('Swati', 'S2 Design & Database'),
    'S3': ('Sahid Alam', 'S3 Development & Testing'),
    'S4': ('Madiha Iram', 'S4 Project Management & Documentation'),
}


def rgb(hex_):
    return RGBColor.from_string(hex_)


def pick(path):
    """A path, or a list of paths where the first one that exists wins."""
    for p in ([path] if isinstance(path, str) else path):
        if (ROOT / p).exists():
            return ROOT / p
    raise FileNotFoundError(path)


def lines(text, width_in, size):
    # ponytail: rough Arial width estimate, good enough to stack blocks, checked by rendering
    per_line = max(1, int(width_in / (size / 72 * 0.55)))
    return sum(max(1, math.ceil(len(part) / per_line)) for part in text.split('\n'))


def text(slide, x, y, w, h, runs, size=14, color=INK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, space_after=0):
    """runs: a string, or a list of paragraph strings."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, para in enumerate([runs] if isinstance(runs, str) else runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        r = p.add_run()
        r.text = para
        r.font.name, r.font.size, r.font.bold = FONT, Pt(size), bold
        r.font.color.rgb = rgb(color)
    return box


def rect(slide, x, y, w, h, fill=TINT, line=None):
    shp = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = rgb(fill)
    if line:
        shp.line.color.rgb = rgb(line)
        shp.line.width = Pt(0.75)
    else:
        shp.line.fill.background()
    shp._element.remove(shp._element.find(qn('p:style')))  # no theme shadow
    return shp


def picture(slide, path, x, y, w, h, border=False):
    """Fit an image inside the box, keep its ratio, centre it."""
    src = pick(path)
    with Image.open(src) as im:
        ratio = im.width / im.height
    pw, ph = (w, w / ratio) if w / ratio <= h else (h * ratio, h)
    px, py = x + (w - pw) / 2, y + (h - ph) / 2
    pic = slide.shapes.add_picture(str(src), Inches(px), Inches(py), Inches(pw), Inches(ph))
    if border:
        pic.line.color.rgb = rgb(LINE)
        pic.line.width = Pt(0.75)
    return px, py, pw, ph


def table(slide, rows, x, y, w, col_w, size=12, row_h=0.34):
    shape = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y),
                                   Inches(w), Inches(row_h * len(rows)))
    tbl = shape.table
    for c, cw in enumerate(col_w):
        tbl.columns[c].width = Inches(cw)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = tbl.cell(r, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = rgb(NAVY if r == 0 else ('FFFFFF' if r % 2 else 'F6F8FB'))
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            run = p.add_run()
            run.text = val
            run.font.name, run.font.size = FONT, Pt(size)
            run.font.bold = r == 0 or c == 0
            run.font.color.rgb = rgb('FFFFFF' if r == 0 else (NAVY if c == 0 else INK))
    return shape


def flow(slide, paras, x, y, w, h):
    """One text box, paragraphs flow on their own: ('h'|'p'|'b', text)."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, (kind, val) in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_before = Pt(14 if kind == 'h' and i else 0)
        p.space_after = Pt(6)
        if kind == 'b':
            pPr = p._p.get_or_add_pPr()
            pPr.set('marL', str(Inches(0.25)))
            pPr.set('indent', str(-Inches(0.25)))
            pPr.append(pPr.makeelement(qn('a:buFont'), {'typeface': FONT}))
            pPr.append(pPr.makeelement(qn('a:buChar'), {'char': '\u2022'}))
        r = p.add_run()
        r.text = val
        r.font.name, r.font.size, r.font.bold = FONT, Pt(14), kind == 'h'
        r.font.color.rgb = rgb(NAVY if kind == 'h' else INK)


def side(slide, blocks, x, y, w, bottom=6.8):
    """Steps are drawn where they fall, a note sits at the bottom of the column,
    headings, paragraphs and bullets flow in one text box in between."""
    note = next((b['note'] for b in blocks if 'note' in b), None)
    if note:
        n = lines(note, w - 0.3, 12)
        nh = n * 0.21 + 0.26
        rect(slide, x, bottom - nh, w, nh)
        text(slide, x + 0.15, bottom - nh + 0.13, w - 0.3, nh - 0.26, note, 12, INK)
        bottom -= nh + 0.25
    paras = []
    for b in blocks:
        if 'steps' in b:
            if paras:  # ponytail: only a short heading ever comes before steps
                flow(slide, paras, x, y, w, 0.4)
                y += 0.45 * len(paras)
                paras = []
            for n, item in enumerate(b['steps'], 1):
                rect(slide, x, y, 0.36, 0.36, NAVY)
                text(slide, x, y, 0.36, 0.36, str(n), 13, 'FFFFFF', True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
                text(slide, x + 0.5, y + 0.03, w - 0.5, 0.5, item, 14)
                y += max(0.52, lines(item, w - 0.5, 14) * 0.25 + 0.22)
            y += 0.15
        paras += [('h', b['h'])] if 'h' in b else []
        paras += [('p', b['p'])] if 'p' in b else []
        paras += [('b', t) for t in b.get('bullets', [])]
    if paras:
        flow(slide, paras, x, y, w, bottom - y)


def who(data, short=False):
    keys = data['speaker'] if isinstance(data['speaker'], list) else [data['speaker']]
    if len(keys) == 1 and not short:
        return '{}, {}'.format(*SPEAKERS[keys[0]])
    return ', then '.join(f'{SPEAKERS[k][0]} ({k})' for k in keys)


def frame(slide, data, n, total):
    text(slide, 0.6, 0.38, 12, 0.3, data['kicker'], 11, MUTED, True)
    text(slide, 0.6, 0.66, 12.1, 0.7, data['title'], 28, NAVY, True)
    text(slide, 0.6, 7.03, 6, 0.25, 'Online Student Attendance & Academic Monitoring System', 10, MUTED)
    text(slide, 5.7, 7.03, 7.03, 0.25, f'{who(data)}     {n} / {total}', 10, NAVY, True, PP_ALIGN.RIGHT)


def title_slide(slide, data):
    text(slide, 0.6, 0.45, 12, 0.3, data['kicker'], 12, MUTED, True)
    text(slide, 0.6, 0.8, 12.1, 1.3, data['title'], 34, NAVY, True)
    text(slide, 0.6, 2.15, 12, 0.4, data['subtitle'], 16, INK)
    rows = [['Team member', 'Role', 'What they did']] + data['team']
    table(slide, rows, 0.6, 2.85, W - 1.2, [1.9, 3.35, 6.88], 13, 0.62)
    text(slide, 0.6, 6.55, 6, 0.3, data['footer'], 12, MUTED)
    text(slide, 5.7, 7.03, 7.03, 0.25, who(data), 10, NAVY, True, PP_ALIGN.RIGHT)


def build():
    slides = json.loads((HERE / 'slides.json').read_text())
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    md = ['# Slides and speaker notes', '',
          'Generated from `slides.json` by `build_deck.py`. Edit the JSON, not this file.', '']
    total_s = 0
    for n, d in enumerate(slides, 1):
        s = prs.slides.add_slide(prs.slide_layouts[6])
        lay = d['layout']
        if lay == 'title':
            title_slide(s, d)
        else:
            frame(s, d, n, len(slides))
        top, bottom = 1.55, 6.8
        if lay == 'figure_text':
            iw = d.get('image_w', 8.0)
            picture(s, d['image'], 0.6, top, iw, bottom - top, d.get('border', False))
            sx = 0.6 + iw + 0.45
            side(s, d['side'], sx, top + 0.05, W - 0.6 - sx)
        elif lay == 'free':  # images and text in boxes given in slides.json, [x, y, w, h] in inches
            for f in d['figures']:
                picture(s, f['image'], *f['box'], f.get('border', False))
            for blk in d.get('sides', []):
                side(s, blk['blocks'], *blk['box'])
            for c in d.get('captions', []):
                text(s, *c['box'], c['text'], c.get('size', 13), INK)
        elif lay == 'text_steps':
            side(s, d['left'], 0.6, top + 0.05, 6.6)
            rect(s, 7.65, top, 5.08, 4.9)
            side(s, d['right'], 7.95, top + 0.3, 4.5)
        elif lay == 'table':
            table(s, d['rows'], 0.6, top + 0.05, W - 1.2, d['col_w'], d.get('size', 13), d.get('row_h', 0.5))
            if d.get('below'):
                side(s, d['below'], 0.6, d.get('below_y', 5.6), W - 1.2)
        s.notes_slide.notes_text_frame.text = f"Speaker: {who(d)}. About {d['seconds']} seconds.\n\n{d['notes']}"
        total_s += d['seconds']
        md += [f"## {n}. {d['title']}", '', f"Speaker: {who(d)}. About {d['seconds']} seconds.", '',
               d['notes'], '']
    md.insert(4, f'Total planned time: {total_s // 60} min {total_s % 60} s across {len(slides)} slides.\n')
    prs.core_properties.title = 'Online Student Attendance & Academic Monitoring System'
    prs.core_properties.author = 'Team AAM'
    prs.save(HERE / 'AAM_PRESENTATION.pptx')
    (HERE / 'SLIDES.md').write_text('\n'.join(md).rstrip() + '\n')
    print(f'Built {len(slides)} slides, {total_s} s planned')


if __name__ == '__main__':
    build()
