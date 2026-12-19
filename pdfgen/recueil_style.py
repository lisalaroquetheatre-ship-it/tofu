import os
import hashlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.utils import ImageReader

PAGE_W, PAGE_H = A4
X0 = 46.0
X1 = 549.0
CW = X1 - X0
BOTTOM = 770.0
MPL_FONTS = os.path.join(matplotlib.get_data_path(), "fonts", "ttf")
HERE = os.path.dirname(os.path.abspath(__file__))
ASSET_DIR = os.path.join(HERE, "assets")
FORM_DIR = os.path.join(ASSET_DIR, "formulas")
os.makedirs(FORM_DIR, exist_ok=True)

pdfmetrics.registerFont(TTFont("DVS", os.path.join(MPL_FONTS, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVS-SemiBold", os.path.join(MPL_FONTS, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVS-Bold", os.path.join(MPL_FONTS, "DejaVuSans-Bold.ttf")))
registerFontFamily("DVS", normal="DVS", bold="DVS-Bold", italic="DVS", boldItalic="DVS-Bold")
registerFontFamily("DVS-SemiBold", normal="DVS-SemiBold", bold="DVS-Bold", italic="DVS-SemiBold", boldItalic="DVS-Bold")

DARK = colors.HexColor("#24221d")
GRAY = colors.HexColor("#6d6a61")
LIGHT_GRAY = colors.HexColor("#a8a59d")
RULE = colors.HexColor("#e5e0d5")
ALT_BG = colors.HexColor("#fbf9f3")
WHITE = colors.white
HEADER_TEXT = "Recueil technique — formulaire d’ingénierie"

plt.rcParams["mathtext.fontset"] = "dejavuserif"
plt.rcParams["font.family"] = "DejaVu Sans"


def tint(color, amount=0.6):
    return colors.HexColor("#%02x%02x%02x" % (
        round((color.red * (1 - amount) + amount) * 255),
        round((color.green * (1 - amount) + amount) * 255),
        round((color.blue * (1 - amount) + amount) * 255),
    ))


def formula_image(tex, fs=12, color="#24221d"):
    key = hashlib.md5(f"{tex}|{fs}|{color}".encode()).hexdigest()[:14]
    path = os.path.join(FORM_DIR, key + ".png")
    if not os.path.exists(path):
        fig = plt.figure(figsize=(1, 1))
        fig.text(0, 0, tex, fontsize=fs, color=color)
        fig.savefig(path, dpi=300, bbox_inches="tight", transparent=True, pad_inches=0.03)
        plt.close(fig)
    with Image.open(path) as im:
        w, h = im.size
    return path, w * 72.0 / 300.0, h * 72.0 / 300.0


def wrap_lines(text, font, size, width):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        candidate = word if not current else current + " " + word
        if pdfmetrics.stringWidth(candidate, font, size) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines or [""]


class RecueilPDF:
    def __init__(self, path, start_page=35):
        self.c = canvas.Canvas(path, pagesize=A4)
        self.page_number = start_page
        self.page_open = False
        self.y = 46.0
        self.current_subsection = None
        self.accent = colors.HexColor("#6b6a34")

    def text(self, x, top, text, font="DVS", size=9, color=DARK):
        self.c.setFont(font, size)
        self.c.setFillColor(color)
        self.c.drawString(x, PAGE_H - top - size, text)

    def paragraph(self, text, top=None, x=X0, width=CW, size=9.1, leading=11.0,
                  color=GRAY, font="DVS", align=TA_LEFT, space_after=5):
        style = ParagraphStyle("p", fontName=font, fontSize=size, leading=leading,
                               textColor=color, alignment=align)
        p = Paragraph(text, style)
        w, h = p.wrap(width, 1000)
        if top is None:
            top = self.y
        p.drawOn(self.c, x, PAGE_H - top - h)
        self.y = top + h + space_after
        return h

    def running_header_footer(self):
        self.text(X0, 22, HEADER_TEXT, "DVS", 7.2, GRAY)
        self.c.setStrokeColor(RULE)
        self.c.setLineWidth(1)
        self.c.line(X0, PAGE_H - 35, X1 + 0.3, PAGE_H - 35)
        self.c.setFont("DVS", 7.5)
        self.c.setFillColor(LIGHT_GRAY)
        self.c.drawCentredString(PAGE_W / 2, 20, str(self.page_number))

    def new_page(self, chapter_start=False, number=None, title=None, subtitle=None,
                 accent=None, light_accent=None):
        if self.page_open:
            self.c.showPage()
            self.page_number += 1
        self.page_open = True
        self.running_header_footer()
        self.y = 46.0
        if chapter_start:
            self.accent = accent
            light = light_accent or tint(accent, 0.6)
            self.c.setFillColor(accent)
            self.c.roundRect(X0, PAGE_H - 124, CW, 78, 6, stroke=0, fill=1)
            self.text(62, 62, number, "DVS-Bold", 31, light)
            self.text(108, 60, title, "DVS-Bold", 18.6, WHITE)
            self.text(108, 88.8, subtitle, "DVS", 8.5, tint(accent, 0.88))
            self.y = 132.0
            self.current_subsection = None
        elif self.current_subsection:
            code, sub_title, sub_accent = self.current_subsection
            self.draw_subsection(code, sub_title, sub_accent, 49)

    def draw_subsection(self, code, title, accent, top):
        self.c.setFillColor(accent)
        self.c.rect(X0, PAGE_H - top - 18, 3.5, 18, stroke=0, fill=1)
        self.text(57, top + 1.2, code, "DVS-Bold", 8, accent)
        self.text(57, top + 11.4, title, "DVS-Bold", 12, DARK)
        self.y = top + 28

    def start_subsection(self, code, title, accent=None, first=False):
        accent = accent or self.accent
        if first:
            top = max(172.0, self.y + 8)
        else:
            if self.y + 70 > BOTTOM:
                self.current_subsection = None
                self.new_page()
                top = 49.0
            else:
                top = self.y + 8
        self.draw_subsection(code, title, accent, top)
        self.current_subsection = (code, title, accent)

    def ensure_space(self, height):
        if self.y + height > BOTTOM:
            self.new_page()
        if self.y + height > BOTTOM:
            raise RuntimeError(f"Bloc trop haut pour une page: {height:.1f}")

    def formula_card(self, title, tex, units, utility, fs=12, accent=None):
        accent = accent or self.accent
        path, fw, fh = formula_image(tex, fs=fs)
        max_w = CW - 18
        if fw > max_w:
            fh *= max_w / fw
            fw = max_w
        unit_style = ParagraphStyle("u", fontName="DVS", fontSize=7.7, leading=9.5, textColor=GRAY)
        util_style = ParagraphStyle("x", fontName="DVS", fontSize=8.2, leading=10.2, textColor=DARK)
        unit_p = Paragraph(units, unit_style)
        util_p = Paragraph(utility, util_style)
        _, uh = unit_p.wrap(CW - 18, 1000)
        _, xh = util_p.wrap(CW - 18, 1000)
        card_h = 6 + 12 + 3 + fh + 3 + uh + 2 + xh + 6
        self.ensure_space(card_h + 5)
        top = self.y
        self.c.setFillColor(WHITE)
        self.c.rect(X0, PAGE_H - top - card_h, CW, card_h, stroke=0, fill=1)
        self.c.setFillColor(accent)
        self.c.rect(X0, PAGE_H - top - card_h, 2.2, card_h, stroke=0, fill=1)
        self.c.setStrokeColor(RULE)
        self.c.setLineWidth(0.55)
        self.c.line(X0, PAGE_H - top - card_h, X1, PAGE_H - top - card_h)
        self.text(55, top + 6, title, "DVS-SemiBold", 9.2, DARK)
        formula_top = top + 6 + 12 + 3
        self.c.drawImage(ImageReader(path), 55, PAGE_H - formula_top - fh,
                         width=fw, height=fh, mask="auto")
        units_top = formula_top + fh + 3
        unit_p.drawOn(self.c, 55, PAGE_H - units_top - uh)
        util_top = units_top + uh + 2
        util_p.drawOn(self.c, 55, PAGE_H - util_top - xh)
        self.y = top + card_h + 5

    def figure(self, path, caption, max_w=CW, max_h=310):
        with Image.open(path) as im:
            w, h = im.size
        natural_w = w * 72.0 / 220.0
        natural_h = h * 72.0 / 220.0
        width = min(natural_w, max_w)
        height = natural_h * width / natural_w
        if height > max_h:
            height = max_h
            width = natural_w * max_h / natural_h
        cap_style = ParagraphStyle("cap", fontName="DVS", fontSize=7.8, leading=9.5,
                                   textColor=GRAY, alignment=TA_CENTER)
        cap = Paragraph(caption, cap_style)
        _, ch = cap.wrap(CW, 1000)
        total = height + 3 + ch + 8
        self.ensure_space(total)
        top = self.y
        x = X0 + (CW - width) / 2
        self.c.drawImage(ImageReader(path), x, PAGE_H - top - height,
                         width=width, height=height, mask="auto")
        cap.drawOn(self.c, X0, PAGE_H - (top + height + 3) - ch)
        self.y = top + total

    def table(self, headers, rows, col_widths, accent=None, font_size=8.0):
        accent = accent or self.accent
        scale = CW / sum(col_widths)
        col_widths = [w * scale for w in col_widths]
        head_style = ParagraphStyle("h", fontName="DVS-Bold", fontSize=7.6, leading=9.2, textColor=WHITE)
        body_style = ParagraphStyle("b", fontName="DVS", fontSize=font_size, leading=font_size + 1.8, textColor=DARK)
        head_paras = [Paragraph(h, head_style) for h in headers]
        head_heights = [p.wrap(w - 10, 1000)[1] for p, w in zip(head_paras, col_widths)]
        head_h = max(head_heights) + 8
        body = []
        row_heights = []
        for row in rows:
            paras = [Paragraph(str(cell), body_style) for cell in row]
            heights = [p.wrap(w - 10, 1000)[1] for p, w in zip(paras, col_widths)]
            rh = max(heights) + 8
            body.append((paras, heights))
            row_heights.append(rh)
        total = head_h + sum(row_heights)
        self.ensure_space(total + 8)
        top = self.y
        self.c.setFillColor(accent)
        self.c.rect(X0, PAGE_H - top - head_h, CW, head_h, stroke=0, fill=1)
        x = X0
        for p, w, h in zip(head_paras, col_widths, head_heights):
            p.drawOn(self.c, x + 5, PAGE_H - top - 4 - h)
            x += w
        y = top + head_h
        for row_index, ((paras, heights), rh) in enumerate(zip(body, row_heights)):
            self.c.setFillColor(ALT_BG if row_index % 2 == 0 else WHITE)
            self.c.rect(X0, PAGE_H - y - rh, CW, rh, stroke=0, fill=1)
            x = X0
            for p, w, h in zip(paras, col_widths, heights):
                p.drawOn(self.c, x + 5, PAGE_H - y - 4 - h)
                x += w
            y += rh
        self.c.setStrokeColor(RULE)
        self.c.setLineWidth(0.35)
        self.c.rect(X0, PAGE_H - top - total, CW, total, stroke=1, fill=0)
        x = X0
        for w in col_widths[:-1]:
            x += w
            self.c.line(x, PAGE_H - top, x, PAGE_H - top - total)
        y = top + head_h
        self.c.line(X0, PAGE_H - y, X1, PAGE_H - y)
        for rh in row_heights:
            y += rh
            self.c.line(X0, PAGE_H - y, X1, PAGE_H - y)
        self.y = top + total + 8

    def formula_table(self, rows, accent=None, col_widths=(180, 323)):
        from xml.sax.saxutils import escape

        accent = accent or self.accent
        scale = CW / sum(col_widths)
        left_w, right_w = [w * scale for w in col_widths]
        head_h = 21.0
        head_style = ParagraphStyle("fh", fontName="DVS-Bold", fontSize=7.6, leading=9.2, textColor=WHITE)
        left_style = ParagraphStyle("fl", fontName="DVS", fontSize=8.0, leading=10.0, textColor=DARK)
        unit_style = ParagraphStyle("fu", fontName="DVS", fontSize=7.6, leading=9.4, textColor=GRAY)
        util_style = ParagraphStyle("fx", fontName="DVS", fontSize=7.8, leading=9.7, textColor=DARK)
        head_left = Paragraph("Concept / définition", head_style)
        head_right = Paragraph("Formule et unités SI", head_style)
        head_left.wrap(left_w - 12, 1000)
        head_right.wrap(right_w - 12, 1000)
        prepared = []
        total = head_h
        for row in rows:
            left_p = Paragraph(
                "<b>" + escape(str(row["concept"])) + "</b><br/>" + escape(str(row.get("definition", ""))),
                left_style,
            )
            path, fw, fh = formula_image(row["tex"], fs=row.get("fs", 12))
            max_fw = right_w - 12
            if fw > max_fw:
                fh *= max_fw / fw
                fw = max_fw
            unit_p = Paragraph(escape(str(row["units"])), unit_style)
            util_p = Paragraph(escape(str(row["utility"])), util_style)
            lw = left_w - 12
            rw = right_w - 12
            _, lh = left_p.wrap(lw, 1000)
            _, uw = unit_p.wrap(rw, 1000)
            _, xh = util_p.wrap(rw, 1000)
            rh = max(lh + 8, fh + uw + xh + 13)
            prepared.append((left_p, path, fw, fh, unit_p, util_p, lh, uw, xh, rh))
            total += rh
        self.ensure_space(total + 8)
        top = self.y
        self.c.setFillColor(accent)
        self.c.rect(X0, PAGE_H - top - head_h, CW, head_h, stroke=0, fill=1)
        head_left.drawOn(self.c, X0 + 6, PAGE_H - top - 5 - 9.2)
        head_right.drawOn(self.c, X0 + left_w + 6, PAGE_H - top - 5 - 9.2)
        y = top + head_h
        for index, (left_p, path, fw, fh, unit_p, util_p, lh, uw, xh, rh) in enumerate(prepared):
            self.c.setFillColor(ALT_BG if index % 2 == 0 else WHITE)
            self.c.rect(X0, PAGE_H - y - rh, CW, rh, stroke=0, fill=1)
            left_p.drawOn(self.c, X0 + 6, PAGE_H - y - 4 - lh)
            formula_top = y + 4
            self.c.drawImage(ImageReader(path), X0 + left_w + 6, PAGE_H - formula_top - fh,
                             width=fw, height=fh, mask="auto")
            units_top = formula_top + fh + 3
            unit_p.drawOn(self.c, X0 + left_w + 6, PAGE_H - units_top - uw)
            util_top = units_top + uw + 2
            util_p.drawOn(self.c, X0 + left_w + 6, PAGE_H - util_top - xh)
            y += rh
        self.c.setStrokeColor(RULE)
        self.c.setLineWidth(0.35)
        self.c.rect(X0, PAGE_H - top - total, CW, total, stroke=1, fill=0)
        self.c.line(X0 + left_w, PAGE_H - top, X0 + left_w, PAGE_H - top - total)
        self.c.line(X0, PAGE_H - top - head_h, X1, PAGE_H - top - head_h)
        y = top + head_h
        for *_, rh in prepared:
            y += rh
            self.c.line(X0, PAGE_H - y, X1, PAGE_H - y)
        self.y = top + total + 8

    def alert(self, title, text, accent=None):
        accent = accent or self.accent
        bg = tint(accent, 0.9)
        style = ParagraphStyle("a", fontName="DVS", fontSize=8.2, leading=10.2, textColor=DARK)
        p = Paragraph(text, style)
        _, ph = p.wrap(CW - 24, 1000)
        box_h = max(30, 12 + ph + 12)
        self.ensure_space(box_h + 6)
        top = self.y
        self.c.setFillColor(bg)
        self.c.rect(X0, PAGE_H - top - box_h, CW, box_h, stroke=0, fill=1)
        self.c.setFillColor(accent)
        self.c.rect(X0, PAGE_H - top - box_h, 3, box_h, stroke=0, fill=1)
        self.text(55, top + 6, title, "DVS-Bold", 8, accent)
        p.drawOn(self.c, 55, PAGE_H - (top + 18) - ph)
        self.y = top + box_h + 6

    def save(self):
        self.c.save()
        return self.page_number
