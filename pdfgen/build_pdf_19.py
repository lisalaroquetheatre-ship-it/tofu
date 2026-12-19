import os
import math
import matplotlib
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Flowable
)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MPL_FONTS = os.path.join(matplotlib.get_data_path(), 'fonts', 'ttf')
pdfmetrics.registerFont(TTFont('DVS', os.path.join(MPL_FONTS, 'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('DVS-Bold', os.path.join(MPL_FONTS, 'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFontFamily('DVS', normal='DVS', bold='DVS-Bold', italic='DVS', boldItalic='DVS-Bold')

OUT_PDF = os.environ.get('PDF_19_OUT', os.path.join(ROOT, 'Chapitre_19_Le_mouvement_et_la_cinematique.pdf'))

DARK = HexColor('#24221D')
GREY = HexColor('#6D6A61')
BROWN = HexColor('#8A5B38')
TEAL = HexColor('#1F6B67')
OLIVE = HexColor('#6B6A34')
GRID = HexColor('#E5E0D5')
LIGHT = HexColor('#FBF9F3')
CREAM = HexColor('#F3EFEB')
PALE = HexColor('#F0F0EB')
WHITE = colors.white

PAGE_W, PAGE_H = A4
CONTENT_W = PAGE_W - 92

styles = {
    'body': ParagraphStyle('body', fontName='DVS', fontSize=9.1, leading=12.2, textColor=GREY, spaceAfter=5),
    'body_dark': ParagraphStyle('body_dark', fontName='DVS', fontSize=9.1, leading=12.2, textColor=DARK, spaceAfter=5),
    'small': ParagraphStyle('small', fontName='DVS', fontSize=7.8, leading=10.2, textColor=GREY, spaceAfter=4),
    'caption': ParagraphStyle('caption', fontName='DVS', fontSize=7.8, leading=10.2, textColor=GREY, spaceBefore=3, spaceAfter=7),
    'h3': ParagraphStyle('h3', fontName='DVS-Bold', fontSize=10.2, leading=13, textColor=DARK, spaceBefore=5, spaceAfter=4),
    'table_head': ParagraphStyle('table_head', fontName='DVS-Bold', fontSize=7.6, leading=9.5, textColor=WHITE),
    'table_left': ParagraphStyle('table_left', fontName='DVS', fontSize=7.8, leading=10.1, textColor=DARK),
    'table_right': ParagraphStyle('table_right', fontName='DVS', fontSize=7.8, leading=10.1, textColor=DARK),
    'callout_title': ParagraphStyle('callout_title', fontName='DVS-Bold', fontSize=8.2, leading=10.5),
    'callout_body': ParagraphStyle('callout_body', fontName='DVS', fontSize=8.2, leading=10.8, textColor=DARK),
}

INTRO = (
    'La <b>cinématique</b> étudie le mouvement <b>sans ses causes</b> : les forces ne sont pas prises en compte. '
    'Le choix du <b>référentiel</b> est indispensable. Un <b>repère d’espace-temps</b> associe le repère spatial '
    '(O, x, y) et la date t pour localiser un point matériel.'
)

ROWS_19A = [
    ('Vecteur position', 'Localiser le point M dans le repère cartésien.', 'OM = x i + y j', 'OM : m ; x, y : m.'),
    ('Norme de la vitesse', 'Calculer la vitesse à partir de ses composantes.', 'v = √(vₓ² + vᵧ²)', 'v : m/s ; vₓ, vᵧ : m/s.'),
    ('Vecteur accélération', 'Dériver la vitesse par rapport au temps.', 'a = dv/dt = d²OM/dt²', 'a : m/s² ; v : m/s ; t : s.'),
    ('Lien dérivation', 'Passer de la position à la vitesse, puis à l’accélération.', 'v = dx/dt ; a = dv/dt', 'x : m ; v : m/s ; a : m/s² ; t : s.'),
]

ROWS_MRU = [
    ('Vitesse constante', 'Calculer la vitesse moyenne sur un intervalle.', 'v = d / t', 'v : m/s ; d : m ; t : s.'),
    ('Équation horaire', 'Décrire la position à l’instant t.', 'x(t) = v t + x₀', 'x, x₀ : m ; v : m/s ; t : s.'),
    ('Distance parcourue', 'Calculer la distance sans changement de sens.', 'd = v t', 'd : m ; v : m/s ; t : s.'),
    ('Accélération', 'Caractériser l’absence de variation de vitesse.', 'a = 0', 'a : m/s².'),
]

ROWS_MRUV = [
    ('Accélération constante', 'Calculer l’accélération moyenne.', 'a = Δv / Δt', 'a : m/s² ; Δv : m/s ; Δt : s.'),
    ('Vitesse', 'Calculer la vitesse à l’instant t.', 'v(t) = a t + v₀', 'v, v₀ : m/s ; a : m/s² ; t : s.'),
    ('Position', 'Calculer la position à l’instant t.', 'x(t) = ½ a t² + v₀ t + x₀', 'x, x₀ : m ; v₀ : m/s ; a : m/s² ; t : s.'),
    ('Relation sans le temps', 'Relier vitesses et position sans connaître t.', 'v² − v₀² = 2a(x − x₀)', 'v, v₀ : m/s ; a : m/s² ; x, x₀ : m.'),
    ('Distance depuis l’origine', 'Calculer d lorsque x₀ = 0.', 'd = v₀ t + ½ a t²', 'd : m ; v₀ : m/s ; a : m/s² ; t : s.'),
]

ROWS_MRUA = [
    ('Accélération positive', 'Caractériser le mouvement accéléré pour v₀ > 0.', 'a = cste > 0 et a·v > 0', 'a : m/s² ; v : m/s.'),
    ('Distance avec v₀ = 0', 'Calculer la distance depuis l’arrêt initial.', 'd = ½ a t²', 'd : m ; a : m/s² ; t : s.'),
    ('Relation sans le temps', 'Relier la vitesse finale à la distance.', 'v² = v₀² + 2ad', 'v, v₀ : m/s ; a : m/s² ; d : m.'),
]

ROWS_GLOBAL = [
    ('Décélération pour s’arrêter', 'Déterminer l’accélération signée nécessaire à l’arrêt sur d.', 'a_arrêt = −v₀² / (2d)', 'a_arrêt : m/s² ; v₀ : m/s ; d : m.'),
    ('Module de décélération', 'Calculer la décélération positive nécessaire.', 'a_frein = v₀² / (2d)', 'a_frein : m/s² ; v₀ : m/s ; d : m.'),
    ('Distance de réaction', 'Calculer la distance parcourue pendant le temps de réaction.', 'd_reaction = v₀ t_reaction', 'd : m ; v₀ : m/s ; t : s.'),
    ('Distance de freinage', 'Calculer la distance pendant le freinage à accélération constante.', 'd_freinage = v₀² / (2|a|)', 'd : m ; v₀ : m/s ; a : m/s².'),
    ('Distance d’arrêt', 'Additionner les distances de réaction et de freinage.', 'd_arrêt = d_reaction + d_freinage', 'Toutes les distances : m.'),
    ('Méthode du demi-tour', 'Trouver l’instant d’annulation de la vitesse.', 't₀ = −v₀ / a ; x(t₀) = x₀ − v₀² / (2a)', 't₀ : s ; x, x₀ : m ; v₀ : m/s ; a : m/s².'),
]

ROWS_ROTATION = [
    ('Translation ↔ rotation', 'Associer la position à l’angle de rotation.', 'x ↔ θ', 'x : m ; θ : rad.'),
    ('Vitesse ↔ vitesse angulaire', 'Passer de la vitesse linéaire à la vitesse angulaire.', 'v ↔ ω', 'v : m/s ; ω : rad/s.'),
    ('Accélération ↔ accélération angulaire', 'Passer de l’accélération tangentielle à l’accélération angulaire.', 'aₜ ↔ α', 'aₜ : m/s² ; α : rad/s².'),
    ('Passer de la rotation à la translation', 'Calculer la vitesse et l’accélération tangentielle d’un point à distance R.', 'v = Rω ; aₜ = Rα', 'v : m/s ; aₜ : m/s² ; R : m ; ω : rad/s ; α : rad/s².'),
]

CAPTIONS = {
    'repere': 'Schéma 19.1 — Repère cartésien (O, x, y). Le point M est relié à O par le vecteur position OM ; ses projections en pointillés donnent les coordonnées x et y.',
    'mru': 'Schéma 19.2 — MRU : positions successives équidistantes et vecteurs vitesse de même longueur. Graphiques : x(t) droite affine, v(t) horizontale constante, a(t) nulle.',
    'mruv': 'Schéma 19.3 — MRUV : espacement des points qui varie régulièrement. En accélération, les intervalles augmentent ; en décélération, ils diminuent. Graphiques : x(t) parabole, v(t) affine, a(t) constante non nulle.',
    'mrua': 'Schéma 19.4 — MRUA : les vecteurs vitesse sont de plus en plus longs et les positions successives s’écartent. La vitesse v(t) est une droite affine de pente a > 0.',
    'freinage': 'Schéma 19.5 — Arrêt d’un véhicule. La distance de réaction est parcourue en MRU à vitesse constante ; la distance de freinage est parcourue en MRUV jusqu’à v = 0. La distance d’arrêt est leur somme.',
    'rotation': 'Schéma 19.6 — Point M à distance R de l’axe de rotation. La vitesse v est tangente au cercle, ω est représentée par une flèche curviligne et aₜ est tangente au cercle.',
}


def P(text, style='body'):
    return Paragraph(text, styles[style])


def header_footer(canv, doc):
    canv.saveState()
    canv.setFont('DVS', 7.2)
    canv.setFillColor(GREY)
    canv.drawString(46, PAGE_H - 27, 'Recueil technique — formulaire d’ingénierie')
    canv.setStrokeColor(GRID)
    canv.setLineWidth(0.7)
    canv.line(46, PAGE_H - 35, PAGE_W - 46, PAGE_H - 35)
    canv.setFont('DVS', 7.5)
    canv.drawCentredString(PAGE_W / 2, 18, str(34 + doc.page))
    canv.restoreState()


class TitleBlock(Flowable):
    def __init__(self, number, title, subtitle):
        super().__init__()
        self.number, self.title, self.subtitle = number, title, subtitle
        self.height = 78

    def draw(self):
        c = self.canv
        c.setFillColor(BROWN)
        c.rect(0, 0, CONTENT_W, 78, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.setFont('DVS-Bold', 31)
        c.drawString(16, 25, self.number)
        c.setFont('DVS-Bold', 18.6)
        c.drawString(70, 43, self.title)
        c.setFont('DVS', 8.5)
        c.setFillColor(HexColor('#F1EBE7'))
        c.drawString(70, 20, self.subtitle)


class SectionHeader(Flowable):
    def __init__(self, code, title):
        super().__init__()
        self.code, self.title = code, title
        self.height = 34

    def draw(self):
        c = self.canv
        c.setFillColor(BROWN)
        c.rect(0, 3, 3.5, 27, stroke=0, fill=1)
        c.setFont('DVS-Bold', 8)
        c.drawString(11, 25, self.code)
        c.setFillColor(DARK)
        c.setFont('DVS-Bold', 12)
        c.drawString(11, 8, self.title)


class Diagram19(Flowable):
    def __init__(self, kind, height=145):
        super().__init__()
        self.kind = kind
        self.width = CONTENT_W
        self.height = height

    @staticmethod
    def arrow(c, x1, y1, x2, y2, color=DARK, width=1.2, head=5, both=False):
        c.setStrokeColor(color)
        c.setFillColor(color)
        c.setLineWidth(width)
        c.line(x1, y1, x2, y2)
        ang = math.atan2(y2 - y1, x2 - x1)

        def head_at(x, y, a):
            p = c.beginPath()
            p.moveTo(x, y)
            p.lineTo(x - head * math.cos(a - 0.48), y - head * math.sin(a - 0.48))
            p.lineTo(x - head * math.cos(a + 0.48), y - head * math.sin(a + 0.48))
            p.close()
            c.drawPath(p, stroke=0, fill=1)

        head_at(x2, y2, ang)
        if both:
            head_at(x1, y1, ang + math.pi)

    @staticmethod
    def curved_arrow(c, cx, cy, r, a1, a2, color=TEAL, width=1.2):
        c.setStrokeColor(color)
        c.setFillColor(color)
        c.setLineWidth(width)
        p = c.beginPath()
        for i in range(25):
            a = math.radians(a1 + (a2 - a1) * i / 24)
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            if i == 0:
                p.moveTo(x, y)
            else:
                p.lineTo(x, y)
        c.drawPath(p, stroke=1, fill=0)
        a = math.radians(a2)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        tangent = a + (math.pi / 2 if a2 > a1 else -math.pi / 2)
        head = 5
        tri = c.beginPath()
        tri.moveTo(x, y)
        tri.lineTo(x - head * math.cos(tangent - 0.48), y - head * math.sin(tangent - 0.48))
        tri.lineTo(x - head * math.cos(tangent + 0.48), y - head * math.sin(tangent + 0.48))
        tri.close()
        c.drawPath(tri, stroke=0, fill=1)

    @staticmethod
    def label(c, x, y, text, size=7.5, color=DARK, font='DVS', center=False):
        c.setFillColor(color)
        c.setFont(font, size)
        if center:
            c.drawCentredString(x, y, text)
        else:
            c.drawString(x, y, text)

    def graph(self, x, y, w, h, kind, label):
        c = self.canv
        c.setStrokeColor(GRID)
        c.setLineWidth(0.7)
        c.line(x, y, x, y + h)
        c.line(x, y, x + w, y)
        c.setStrokeColor(TEAL if kind != 'zero' else GREY)
        c.setLineWidth(1.2)
        if kind == 'affine':
            c.line(x + 4, y + 4, x + w - 4, y + h - 4)
        elif kind == 'parabola':
            p = c.beginPath()
            for i in range(21):
                u = i / 20
                px = x + 4 + u * (w - 8)
                py = y + 4 + (u ** 2) * (h - 8)
                if i == 0:
                    p.moveTo(px, py)
                else:
                    p.lineTo(px, py)
            c.drawPath(p, stroke=1, fill=0)
        elif kind == 'horizontal':
            c.line(x + 4, y + h / 2, x + w - 4, y + h / 2)
        elif kind == 'zero':
            c.line(x + 4, y + 3, x + w - 4, y + 3)
        elif kind == 'affine_down':
            c.line(x + 4, y + h - 4, x + w - 4, y + 4)
        self.label(c, x + w + 4, y + h - 8, label, 7, DARK, 'DVS-Bold')

    def draw_repere(self):
        c = self.canv
        ox, oy = 90, 35
        self.arrow(c, ox, oy, ox + 330, oy, DARK, 1.2, 5)
        self.arrow(c, ox, oy, ox, oy + 100, DARK, 1.2, 5)
        self.label(c, ox + 335, oy - 3, 'x', 9, DARK, 'DVS-Bold')
        self.label(c, ox - 4, oy + 105, 'y', 9, DARK, 'DVS-Bold')
        mx, my = 300, 105
        c.setDash(3, 3)
        c.setStrokeColor(GREY)
        c.line(mx, my, mx, oy)
        c.line(mx, my, ox, my)
        c.setDash()
        self.arrow(c, ox, oy, mx, my, BROWN, 1.6, 6)
        c.setFillColor(DARK)
        c.circle(mx, my, 4, stroke=0, fill=1)
        self.label(c, mx + 8, my + 5, 'M', 9, DARK, 'DVS-Bold')
        self.label(c, 180, 65, 'OM', 9, BROWN, 'DVS-Bold')
        self.label(c, mx, oy - 15, 'x', 8, GREY, 'DVS', True)
        self.label(c, ox - 18, my, 'y', 8, GREY, 'DVS', True)
        self.label(c, 370, 85, 'v = dx/dt', 8, TEAL, 'DVS-Bold')
        self.label(c, 370, 62, 'a = dv/dt', 8, TEAL, 'DVS-Bold')

    def draw_mru(self):
        c = self.canv
        self.label(c, 115, 132, 'Positions et vitesses', 8, BROWN, 'DVS-Bold', True)
        c.setStrokeColor(DARK)
        c.line(20, 85, 235, 85)
        for i, x in enumerate([35, 85, 135, 185]):
            c.setFillColor(DARK)
            c.circle(x, 85, 3, stroke=0, fill=1)
            self.label(c, x, 70, f'M{i}', 7, DARK, 'DVS', True)
            self.arrow(c, x, 85, x + 32, 85, TEAL, 1.3, 5)
        self.label(c, 110, 45, 'Δx constant ; v identique', 7.5, GREY, 'DVS', True)
        self.graph(285, 105, 150, 28, 'affine', 'x(t)')
        self.graph(285, 65, 150, 28, 'horizontal', 'v(t)')
        self.graph(285, 25, 150, 28, 'zero', 'a(t) = 0')

    def draw_mruv(self):
        c = self.canv
        self.label(c, 120, 145, 'Accélération : a·v > 0', 7.5, TEAL, 'DVS-Bold', True)
        c.setStrokeColor(DARK)
        c.line(20, 110, 235, 110)
        for i, x in enumerate([30, 65, 115, 180]):
            c.setFillColor(DARK)
            c.circle(x, 110, 3, stroke=0, fill=1)
            self.arrow(c, x, 110, x + 20 + i * 8, 110, TEAL, 1.2, 5)
        self.label(c, 120, 82, 'Décélération : a·v < 0', 7.5, BROWN, 'DVS-Bold', True)
        c.line(20, 60, 235, 60)
        for i, x in enumerate([30, 85, 125, 155]):
            c.setFillColor(DARK)
            c.circle(x, 60, 3, stroke=0, fill=1)
            self.arrow(c, x, 60, x + 38 - i * 8, 60, BROWN, 1.2, 5)
        self.graph(285, 105, 150, 28, 'parabola', 'x(t)')
        self.graph(285, 65, 150, 28, 'affine', 'v(t)')
        self.graph(285, 25, 150, 28, 'horizontal', 'a(t)')

    def draw_mrua(self):
        c = self.canv
        c.setStrokeColor(DARK)
        c.line(25, 75, 460, 75)
        xs = [35, 75, 135, 215, 315]
        for i, x in enumerate(xs):
            c.setFillColor(DARK)
            c.circle(x, 75, 3, stroke=0, fill=1)
            self.label(c, x, 58, f'M{i}', 7, DARK, 'DVS', True)
            self.arrow(c, x, 75, x + 25 + i * 15, 75, TEAL, 1.4, 5)
        self.label(c, 245, 125, 'Vitesse croissante ; intervalles croissants', 8, TEAL, 'DVS-Bold', True)
        self.graph(350, 15, 90, 28, 'affine', 'v(t)')

    def draw_freinage(self):
        c = self.canv
        c.setStrokeColor(DARK)
        c.line(20, 35, 480, 35)
        for x in range(25, 480, 18):
            c.line(x, 35, x - 7, 25)
        c.setFillColor(LIGHT)
        c.setStrokeColor(DARK)
        c.rect(35, 48, 55, 28, stroke=1, fill=1)
        c.circle(48, 45, 6, stroke=1, fill=0)
        c.circle(78, 45, 6, stroke=1, fill=0)
        self.label(c, 62, 88, 'v₀', 9, TEAL, 'DVS-Bold', True)
        self.arrow(c, 100, 65, 180, 65, TEAL, 1.4, 5)
        self.arrow(c, 100, 45, 180, 45, BROWN, 1.2, 5, True)
        self.label(c, 140, 72, 'd_reaction', 7.5, TEAL, 'DVS-Bold', True)
        self.arrow(c, 180, 45, 400, 45, BROWN, 1.2, 5, True)
        self.label(c, 290, 55, 'd_freinage', 7.5, BROWN, 'DVS-Bold', True)
        c.setFillColor(DARK)
        c.circle(400, 45, 4, stroke=0, fill=1)
        self.label(c, 400, 25, 'v = 0', 8, DARK, 'DVS-Bold', True)
        self.label(c, 245, 105, 'd_arrêt = d_reaction + d_freinage', 8.5, DARK, 'DVS-Bold', True)

    def draw_rotation(self):
        c = self.canv
        cx, cy, r = 150, 70, 48
        c.setFillColor(LIGHT)
        c.setStrokeColor(DARK)
        c.circle(cx, cy, r, stroke=1, fill=1)
        c.circle(cx, cy, 4, stroke=1, fill=0)
        self.label(c, cx - 12, cy + 8, 'O', 8, DARK, 'DVS-Bold')
        mx, my = cx + r * 0.72, cy + r * 0.72
        self.arrow(c, cx, cy, mx, my, BROWN, 1.2, 5)
        self.label(c, cx + 25, cy + 28, 'R', 9, BROWN, 'DVS-Bold')
        c.setFillColor(DARK)
        c.circle(mx, my, 4, stroke=0, fill=1)
        self.label(c, mx + 7, my + 5, 'M', 8, DARK, 'DVS-Bold')
        self.arrow(c, mx, my, mx + 65, my + 65, TEAL, 1.5, 6)
        self.label(c, mx + 35, my + 45, 'v', 9, TEAL, 'DVS-Bold')
        self.curved_arrow(c, cx, cy, 30, 40, 310, BROWN)
        self.label(c, cx - 5, cy + 35, 'ω', 10, BROWN, 'DVS-Bold')
        self.label(c, 320, 105, 'v = Rω', 10, DARK, 'DVS-Bold')
        self.label(c, 320, 80, 'aₜ = Rα', 10, DARK, 'DVS-Bold')
        self.label(c, 320, 52, 'R : m ; ω : rad/s', 7.5, GREY)
        self.label(c, 320, 35, 'α : rad/s²', 7.5, GREY)

    def draw(self):
        c = self.canv
        c.saveState()
        if self.kind == 'repere':
            self.draw_repere()
        elif self.kind == 'mru':
            self.draw_mru()
        elif self.kind == 'mruv':
            self.draw_mruv()
        elif self.kind == 'mrua':
            self.draw_mrua()
        elif self.kind == 'freinage':
            self.draw_freinage()
        elif self.kind == 'rotation':
            self.draw_rotation()
        c.restoreState()


def formula_table(rows, left_width=220):
    data = [[P('Concept / action', 'table_head'), P('Formule et unités SI', 'table_head')]]
    for name, action, formula, units in rows:
        left = P(f'<b>{name}</b><br/>{action}', 'table_left')
        right = P(f'{formula}<br/><font color="#6D6A61">{units}</font>', 'table_right')
        data.append([left, right])
    t = Table(data, colWidths=[left_width, CONTENT_W - left_width], repeatRows=1, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), BROWN),
        ('BACKGROUND', (0, 1), (-1, -1), LIGHT),
        ('GRID', (0, 0), (-1, -1), 0.35, GRID),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    return t


def callout(title, body, color=BROWN, bg=CREAM):
    title_style = ParagraphStyle('ct', parent=styles['callout_title'], textColor=color)
    t = Table([[Paragraph(title, title_style)], [Paragraph(body, styles['callout_body'])]], colWidths=[CONTENT_W], hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), bg),
        ('LINEBEFORE', (0, 0), (-1, -1), 3, color),
        ('LEFTPADDING', (0, 0), (-1, -1), 9),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, 0), 6),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 1),
        ('TOPPADDING', (0, 1), (-1, 1), 1),
        ('BOTTOMPADDING', (0, 1), (-1, 1), 6),
    ]))
    return t


def build_chapter(path):
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=46, rightMargin=46, topMargin=46, bottomMargin=42,
                          title='Chapitre 19 — Le mouvement et la cinématique', author='Recueil technique')
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='normal',
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id='main', frames=frame, onPage=header_footer)])
    story = []
    story += [
        TitleBlock('19', 'Le mouvement et la cinématique', 'Repérage, mouvements rectilignes et grandeurs globales'),
        Spacer(1, 12),
        P(INTRO),
        Spacer(1, 4),
        SectionHeader('19A', 'Repérage cartésien (x, y)'),
        formula_table(ROWS_19A),
        Spacer(1, 7),
        Diagram19('repere', 135),
        P(CAPTIONS['repere'], 'caption'),
        callout('POINT DE VIGILANCE — RÉFÉRENTIEL', 'Toujours préciser le référentiel avant de calculer une position, une vitesse ou une accélération. Les grandeurs cinématiques sont relatives au référentiel choisi.', BROWN, CREAM),
        PageBreak(),
    ]
    story += [
        SectionHeader('19E', 'Mouvements rectilignes'),
        P('Le MRU est le cas particulier du MRUV où a = 0. Le MRUA est le cas particulier du MRUV où la vitesse augmente, typiquement a·v > 0 avec v₀ > 0.'),
        SectionHeader('19E1', 'Mouvement Rectiligne Uniforme (MRU)'),
        P('Vitesse constante et accélération nulle. Les positions successives sont équidistantes à durées égales.'),
        formula_table(ROWS_MRU),
        Spacer(1, 7),
        Diagram19('mru', 150),
        P(CAPTIONS['mru'], 'caption'),
        callout('POINT DE VIGILANCE — MRU ET MRUV', 'Poser a = 0 dans les formules du MRUV redonne bien v(t) = v₀, x(t) = v₀t + x₀ et d = v₀t.', BROWN, CREAM),
        PageBreak(),
    ]
    story += [
        SectionHeader('19E2', 'Mouvement Rectiligne Uniformément Varié (MRUV)'),
        P('Accélération constante non nulle. Si a·v > 0, le mouvement est accéléré ; si a·v < 0, il est décéléré.'),
        formula_table(ROWS_MRUV),
        Spacer(1, 7),
        Diagram19('mruv', 155),
        P(CAPTIONS['mruv'], 'caption'),
        callout('FORMULE CRUCIALE — SANS LE TEMPS', 'La relation v² − v₀² = 2a(x − x₀) relie directement vitesses et position. Elle évite de calculer t lorsqu’il n’est pas demandé.', TEAL, PALE),
        PageBreak(),
    ]
    story += [
        SectionHeader('19E3', 'Mouvement Rectiligne Uniformément Accéléré (MRUA)'),
        P('Cas particulier du MRUV où la vitesse augmente. Pour v₀ > 0, cela correspond à a > 0 et a·v > 0.'),
        formula_table(ROWS_MRUA),
        Spacer(1, 7),
        Diagram19('mrua', 145),
        P(CAPTIONS['mrua'], 'caption'),
        callout('PIÈGE CLASSIQUE — MRUV ET MRUA', 'Le MRUA n’est pas un cas général distinct : il applique les formules du MRUV avec la condition de vitesse croissante. En décélération, a·v < 0.', BROWN, CREAM),
        PageBreak(),
    ]
    story += [
        SectionHeader('19E4', 'Grandeurs globales, freinage et arrêt'),
        formula_table(ROWS_GLOBAL),
        Spacer(1, 7),
        Diagram19('freinage', 125),
        P(CAPTIONS['freinage'], 'caption'),
        callout('PIÈGE CLASSIQUE — v = 0 NE SIGNIFIE PAS TOUJOURS DEMI-TOUR', 'Résoudre v(t₀) = 0, vérifier le changement de signe de v autour de t₀, puis calculer x(t₀). Si v touche zéro sans changer de signe, il n’y a pas de demi-tour.', BROWN, CREAM),
        PageBreak(),
    ]
    story += [
        P('<b>DISTINCTIONS CRITIQUES</b>', 'h3'),
        callout('DISTANCE PARCOURUE ET NORME DU DÉPLACEMENT', 'La distance parcourue suit la trajectoire. La norme du déplacement est la distance en ligne droite entre le point initial et le point final. En cas de demi-tour, la distance parcourue est supérieure à la norme du déplacement.', TEAL, PALE),
        Spacer(1, 6),
        callout('VITESSE MOYENNE GLOBALE ET VITESSE INSTANTANÉE', 'La vitesse moyenne globale vaut Δx/Δt sur un intervalle. La vitesse instantanée vaut v(t) = dx/dt à un instant donné.', TEAL, PALE),
        Spacer(1, 6),
        callout('UNITÉS À SURVEILLER', 'Convertir km/h en m/s en divisant par 3,6 ; convertir m/s en km/h en multipliant par 3,6. Utiliser m, s, m/s et m/s² dans les formules.', OLIVE, PALE),
        Spacer(1, 8),
        P('<b>Lien avec la rotation — Chapitre 04C et futur Chapitre 23</b>', 'h3'),
        formula_table(ROWS_ROTATION),
        Spacer(1, 7),
        Diagram19('rotation', 135),
        P(CAPTIONS['rotation'], 'caption'),
    ]
    doc.build(story)


if __name__ == '__main__':
    os.makedirs(os.path.dirname(os.path.abspath(OUT_PDF)), exist_ok=True)
    build_chapter(OUT_PDF)
    print('PDF written:', OUT_PDF)
