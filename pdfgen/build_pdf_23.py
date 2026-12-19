from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Flowable, KeepTogether
)
from reportlab.pdfgen import canvas
from pypdf import PdfReader, PdfWriter
import matplotlib
import os, math

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MPL_FONTS = os.path.join(matplotlib.get_data_path(), 'fonts', 'ttf')

pdfmetrics.registerFont(TTFont('DVS', os.path.join(MPL_FONTS, 'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('DVS-Bold', os.path.join(MPL_FONTS, 'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFontFamily('DVS', normal='DVS', bold='DVS-Bold', italic='DVS', boldItalic='DVS-Bold')

OUT_PDF = os.environ.get('PDF_23_OUT', os.path.join(ROOT, 'Chapitre_23_Synthese_des_mouvements.pdf'))
MERGED_OUT_PDF = os.environ.get('PDF_23_MERGED_OUT', os.path.join(ROOT, 'Recueil_technique_pages_52_a_61.pdf'))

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
    'units': ParagraphStyle('units', fontName='DVS', fontSize=7.4, leading=9.6, textColor=GREY),
    'callout_title': ParagraphStyle('callout_title', fontName='DVS-Bold', fontSize=8.2, leading=10.5),
    'callout_body': ParagraphStyle('callout_body', fontName='DVS', fontSize=8.2, leading=10.8, textColor=DARK),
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
    canv.drawCentredString(PAGE_W / 2, 18, str(57 + doc.page))
    canv.restoreState()


class TitleBlock(Flowable):
    def __init__(self, number, title, subtitle, width=CONTENT_W):
        super().__init__()
        self.number, self.title, self.subtitle, self.width = number, title, subtitle, width
        self.height = 78

    def draw(self):
        c = self.canv
        c.setFillColor(BROWN)
        c.rect(0, 0, self.width, 78, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.setFont('DVS-Bold', 31)
        c.drawString(16, 25, self.number)
        c.setFont('DVS-Bold', 18.6)
        c.drawString(70, 43, self.title)
        c.setFont('DVS', 8.5)
        c.setFillColor(HexColor('#F1EBE7'))
        c.drawString(70, 20, self.subtitle)


class SectionHeader(Flowable):
    def __init__(self, code, title, width=CONTENT_W):
        super().__init__()
        self.code, self.title, self.width = code, title, width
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


class Diagram(Flowable):
    def __init__(self, kind, width=CONTENT_W, height=145):
        super().__init__()
        self.kind, self.width, self.height = kind, width, height

    @staticmethod
    def arrow(c, x1, y1, x2, y2, color=DARK, width=1.2, head=5, both=False):
        c.setStrokeColor(color)
        c.setFillColor(color)
        c.setLineWidth(width)
        c.line(x1, y1, x2, y2)
        ang = math.atan2(y2-y1, x2-x1)
        def head_at(x, y, a):
            p = c.beginPath()
            p.moveTo(x, y)
            p.lineTo(x-head*math.cos(a-0.48), y-head*math.sin(a-0.48))
            p.lineTo(x-head*math.cos(a+0.48), y-head*math.sin(a+0.48))
            p.close()
            c.drawPath(p, stroke=0, fill=1)
        head_at(x2, y2, ang)
        if both:
            head_at(x1, y1, ang+math.pi)

    @staticmethod
    def curved_arrow(c, cx, cy, r, a1, a2, color=TEAL, width=1.2):
        c.setStrokeColor(color)
        c.setFillColor(color)
        c.setLineWidth(width)
        p = c.beginPath()
        steps = 24
        for i in range(steps+1):
            a = math.radians(a1 + (a2-a1)*i/steps)
            x, y = cx+r*math.cos(a), cy+r*math.sin(a)
            if i == 0: p.moveTo(x, y)
            else: p.lineTo(x, y)
        c.drawPath(p, stroke=1, fill=0)
        a = math.radians(a2)
        x, y = cx+r*math.cos(a), cy+r*math.sin(a)
        tangent = a + (math.pi/2 if a2 > a1 else -math.pi/2)
        head = 5
        tri = c.beginPath()
        tri.moveTo(x, y)
        tri.lineTo(x-head*math.cos(tangent-0.48), y-head*math.sin(tangent-0.48))
        tri.lineTo(x-head*math.cos(tangent+0.48), y-head*math.sin(tangent+0.48))
        tri.close()
        c.drawPath(tri, stroke=0, fill=1)

    @staticmethod
    def label(c, x, y, text, size=7.5, color=DARK, font='DVS', center=False):
        c.setFillColor(color)
        c.setFont(font, size)
        if center: c.drawCentredString(x, y, text)
        else: c.drawString(x, y, text)

    def gear(self, cx, cy, r, teeth=12, phase=0):
        c = self.canv
        pts = []
        for i in range(teeth*4):
            a = phase + 2*math.pi*i/(teeth*4)
            rr = r if i % 4 in (1, 2) else r*0.86
            pts.extend([cx+rr*math.cos(a), cy+rr*math.sin(a)])
        p = c.beginPath()
        p.moveTo(pts[0], pts[1])
        for i in range(2, len(pts), 2): p.lineTo(pts[i], pts[i+1])
        p.close()
        c.setFillColor(LIGHT)
        c.setStrokeColor(DARK)
        c.setLineWidth(1)
        c.drawPath(p, stroke=1, fill=1)
        c.setDash(2, 2)
        c.circle(cx, cy, r*0.72, stroke=1, fill=0)
        c.setDash()
        c.circle(cx, cy, 3, stroke=1, fill=0)

    def draw_schema_231(self):
        c = self.canv
        panel_w = self.width/4
        titles = ['ENCASTREMENT', 'PIVOT', 'GLISSIÈRE', 'PIVOT-GLISSANT']
        ddls = ['0 DDL', '1 DDL : rotation', '1 DDL : translation', '2 DDL']
        for i in range(4):
            x = i*panel_w
            if i: c.setStrokeColor(GRID); c.line(x, 10, x, self.height-10)
            self.label(c, x+panel_w/2, self.height-15, titles[i], 6.8, BROWN, 'DVS-Bold', True)
            self.label(c, x+panel_w/2, 12, ddls[i], 7.2, TEAL, 'DVS-Bold', True)
        # Encastrement
        x = panel_w/2
        c.setStrokeColor(DARK); c.setLineWidth(1.4)
        c.line(x-25, 35, x-25, 100)
        for yy in range(38, 100, 10): c.line(x-25, yy, x-34, yy-7)
        c.setFillColor(LIGHT); c.rect(x-25, 58, 58, 16, stroke=1, fill=1)
        self.label(c, x+5, 83, 'solide bloqué', 6.8, GREY, 'DVS', True)
        # Pivot
        x = panel_w*1.5
        c.circle(x, 65, 24, stroke=1, fill=0)
        c.circle(x, 65, 5, stroke=1, fill=0)
        c.setFillColor(DARK); c.circle(x, 65, 2, stroke=0, fill=1)
        c.setStrokeColor(BROWN); c.setLineWidth(5); c.line(x, 65, x+35, 85)
        self.curved_arrow(c, x, 65, 34, 20, 300, TEAL)
        self.label(c, x, 99, 'axe de rotation', 6.8, GREY, 'DVS', True)
        # Glissière
        x = panel_w*2.5
        c.setStrokeColor(DARK); c.setLineWidth(1.2)
        c.line(x-42, 48, x+42, 48); c.line(x-42, 82, x+42, 82)
        c.setFillColor(LIGHT); c.rect(x-20, 52, 40, 26, stroke=1, fill=1)
        self.arrow(c, x-38, 98, x+38, 98, TEAL, 1.2, 5, True)
        self.label(c, x, 103, 'axe de translation', 6.8, GREY, 'DVS', True)
        # Pivot-glissant
        x = panel_w*3.5
        c.circle(x-15, 65, 22, stroke=1, fill=0)
        c.circle(x-15, 65, 4, stroke=1, fill=0)
        c.setStrokeColor(BROWN); c.setLineWidth(4); c.line(x-15, 65, x+35, 65)
        self.curved_arrow(c, x-15, 65, 31, 30, 300, TEAL)
        self.arrow(c, x-5, 98, x+42, 98, TEAL, 1.2, 5, True)
        self.label(c, x+12, 103, 'translation', 6.8, GREY, 'DVS', True)

    def draw_schema_232(self):
        c = self.canv
        cx, cy, r = 155, 72, 48
        c.setStrokeColor(DARK); c.setLineWidth(1.4)
        c.line(45, 20, 440, 20)
        for xx in range(50, 440, 16): c.line(xx, 20, xx-8, 10)
        c.setFillColor(LIGHT); c.circle(cx, cy, r, stroke=1, fill=1)
        c.circle(cx, cy, 4, stroke=1, fill=0)
        self.label(c, cx-12, cy+8, 'O', 8, DARK, 'DVS-Bold')
        self.arrow(c, cx, cy, cx+r*0.72, cy+r*0.72, BROWN, 1.2, 5)
        self.label(c, cx+28, cy+30, 'R', 9, BROWN, 'DVS-Bold')
        self.arrow(c, cx, cy, cx+95, cy, TEAL, 1.5, 6)
        self.label(c, cx+55, cy+10, 'v(O) = Rω', 8, TEAL, 'DVS-Bold')
        self.curved_arrow(c, cx, cy, 30, 40, 310, BROWN)
        self.label(c, cx-5, cy+35, 'ω', 10, BROWN, 'DVS-Bold')
        c.setFillColor(BROWN); c.circle(cx, 20, 4, stroke=0, fill=1)
        self.label(c, cx+10, 25, 'C : v(C) = 0', 8, BROWN, 'DVS-Bold')
        self.label(c, 330, 105, 'Condition de non-glissement', 8, DARK, 'DVS-Bold')
        self.label(c, 330, 86, 'v(C) = v(O) − Rω = 0', 9, DARK)
        self.label(c, 330, 65, 'd = θR', 9, DARK)
        self.label(c, 330, 44, 'θ en rad ; R en m', 7.5, GREY)

    def draw_schema_233(self):
        c = self.canv
        O = (85, 55); A = (124, 94); B = (315, 55)
        c.setDash(3, 3); c.setStrokeColor(GRID); c.circle(O[0], O[1], 55, stroke=1, fill=0); c.setDash()
        c.setStrokeColor(DARK); c.setLineWidth(1.2)
        c.line(45, 55, 455, 55)
        c.setStrokeColor(BROWN); c.setLineWidth(5); c.line(O[0], O[1], A[0], A[1])
        c.setStrokeColor(DARK); c.setLineWidth(4); c.line(A[0], A[1], B[0], B[1])
        c.setFillColor(LIGHT); c.setStrokeColor(TEAL); c.setLineWidth(1.4); c.rect(B[0]-5, B[1]-18, 70, 36, stroke=1, fill=1)
        c.setStrokeColor(DARK); c.rect(B[0]-15, B[1]-28, 95, 56, stroke=1, fill=0)
        for p, name in [(O, 'O'), (A, 'A'), (B, 'B')]:
            c.setFillColor(DARK); c.circle(p[0], p[1], 3, stroke=0, fill=1)
            self.label(c, p[0]-4, p[1]+8, name, 8, DARK, 'DVS-Bold')
        self.curved_arrow(c, O[0], O[1], 35, 20, 300, TEAL)
        self.label(c, 45, 120, 'Manivelle : rotation', 7.5, TEAL, 'DVS-Bold')
        self.label(c, 150, 115, 'Bielle : mouvement plan complexe', 7.5, DARK, 'DVS-Bold')
        self.arrow(c, 335, 100, 415, 100, TEAL, 1.3, 5, True)
        self.label(c, 375, 108, 'Piston : translation', 7.5, TEAL, 'DVS-Bold', True)
        self.label(c, 105, 75, 'r', 8, BROWN, 'DVS-Bold')
        self.label(c, 220, 85, 'L', 8, DARK, 'DVS-Bold')

    def draw_schema_234(self):
        c = self.canv
        self.gear(165, 68, 48, 14, 0.1)
        self.gear(261, 68, 48, 14, 0.1+math.pi/14)
        self.curved_arrow(c, 165, 68, 62, 30, 300, TEAL)
        self.curved_arrow(c, 261, 68, 62, 150, 420, BROWN)
        self.label(c, 165, 68, 'Z₁', 9, DARK, 'DVS-Bold', True)
        self.label(c, 261, 68, 'Z₂', 9, DARK, 'DVS-Bold', True)
        self.label(c, 165, 140, 'ω₁ — sens horaire', 7.5, TEAL, 'DVS-Bold', True)
        self.label(c, 261, 140, 'ω₂ — sens antihoraire', 7.5, BROWN, 'DVS-Bold', True)
        self.label(c, 213, 18, 'Engrenages extérieurs : sens de rotation inversés', 7.5, DARK, 'DVS-Bold', True)
        self.label(c, 390, 105, 'ω₂ / ω₁ = −Z₁ / Z₂', 9, DARK, 'DVS-Bold')
        self.label(c, 390, 82, 'v courroie', 7.5, GREY)
        self.label(c, 390, 65, 'R₁ω₁ = R₂ω₂', 9, DARK)
        self.label(c, 390, 43, 'sans glissement', 7.5, GREY)

    def draw(self):
        c = self.canv
        c.saveState()
        if self.kind == '231': self.draw_schema_231()
        elif self.kind == '232': self.draw_schema_232()
        elif self.kind == '233': self.draw_schema_233()
        elif self.kind == '234': self.draw_schema_234()
        c.restoreState()


def formula_table(rows, left_width=220):
    data = [[P('Concept / action', 'table_head'), P('Formule et unités SI', 'table_head')]]
    for name, action, formula, units in rows:
        left = P(f'<b>{name}</b><br/>{action}', 'table_left')
        right = P(f'{formula}<br/><font color="#6D6A61">{units}</font>', 'table_right')
        data.append([left, right])
    t = Table(data, colWidths=[left_width, CONTENT_W-left_width], repeatRows=1, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BROWN),
        ('BACKGROUND', (0,1), (-1,-1), LIGHT),
        ('GRID', (0,0), (-1,-1), 0.35, GRID),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    return t


def callout(title, body, color=BROWN, bg=CREAM):
    title_style = ParagraphStyle('ct', parent=styles['callout_title'], textColor=color)
    t = Table([[Paragraph(title, title_style)], [Paragraph(body, styles['callout_body'])]], colWidths=[CONTENT_W], hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg),
        ('LINEBEFORE', (0,0), (-1,-1), 3, color),
        ('LEFTPADDING', (0,0), (-1,-1), 9),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,0), 6),
        ('BOTTOMPADDING', (0,0), (-1,0), 1),
        ('TOPPADDING', (0,1), (-1,1), 1),
        ('BOTTOMPADDING', (0,1), (-1,1), 6),
    ]))
    return t


def build_chapter(path):
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=46, rightMargin=46, topMargin=46, bottomMargin=42,
                          title='Chapitre 23 — Synthèse des mouvements', author='Recueil technique')
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='normal', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id='main', frames=frame, onPage=header_footer)])
    story = []

    # Page 58 — introduction et liaisons
    story += [
        TitleBlock('23', 'Synthèse des mouvements', 'Translation, rotation et liaisons du solide indéformable'),
        Spacer(1, 12),
        P('Le Chapitre 23 prolonge les <b>Chapitres 19 et 22</b> : après avoir relié forces et accélération, il devient nécessaire de décrire les mouvements d’un <b>solide indéformable</b>. La translation décrit le déplacement des points ; la rotation décrit le mouvement autour d’un axe. Les <b>liaisons mécaniques</b> contraignent ces mouvements et fixent le nombre de degrés de liberté (DDL).'),
        Spacer(1, 4),
        SectionHeader('23A', 'Liaisons mécaniques et degrés de liberté'),
        P('Identifier la liaison permet de connaître les mouvements relatifs possibles entre deux solides.', 'small'),
        formula_table([
            ('Encastrement', 'Bloquer tous les mouvements relatifs.', 'DDL = 0', 'Aucun mouvement relatif ; solide solidaire du support.'),
            ('Pivot', 'Autoriser une rotation autour d’un axe.', 'DDL = 1 ; rotation autour de l’axe', 'Axe : sans unité ; angle θ : rad.'),
            ('Glissière', 'Autoriser une translation le long d’un axe.', 'DDL = 1 ; translation le long de l’axe', 'Position x : m.'),
            ('Pivot-glissant cylindrique', 'Autoriser rotation et translation indépendantes.', 'DDL = 2', 'θ : rad ; x : m.'),
            ('Liaison hélicoïdale', 'Lier rotation et translation par le pas de vis.', 'x = (p / 2π) θ ; DDL = 1', 'p : m/tr ; θ : rad ; x : m.'),
        ]),
        Spacer(1, 7),
        Diagram('231', height=142),
        P('<b>Schéma 23.1</b> — Représentation normalisée des liaisons. Encastrement : solide bloqué dans un support hachuré. Pivot : cercle d’axe avec flèche de rotation. Glissière : rectangle entre deux rails avec double flèche de translation. Pivot-glissant : cercle d’axe associé à une double flèche axiale. Les axes de liberté sont en vert ; les DDL sont indiqués sous chaque symbole.', 'caption'),
        callout('POINT DE VIGILANCE — PIVOT-GLISSANT ET HÉLICOÏDAL', 'Le <b>pivot-glissant cylindrique</b> possède deux DDL indépendants. La <b>liaison hélicoïdale</b> impose la relation entre rotation et translation : elle ne conserve qu’un DDL.', BROWN, CREAM),
        PageBreak(),
    ]

    # Page 59 — translation rotation
    story += [
        SectionHeader('23B', 'Passage translation ↔ rotation : roulement sans glissement'),
        P('Pour une roue qui roule sans glisser, la vitesse du point de contact est nulle à chaque instant. Cette condition relie la vitesse du centre, le rayon et la vitesse angulaire.'),
        formula_table([
            ('Relier vitesse linéaire et angulaire', 'Calculer la vitesse d’un point à distance R de l’axe.', 'v = R × ω', 'v : m/s ; R : m ; ω : rad/s.'),
            ('Accélération tangentielle', 'Relier la variation de la vitesse angulaire à l’accélération tangentielle.', 'a<sub>t</sub> = R × α', 'a<sub>t</sub> : m/s² ; α : rad/s² ; R : m.'),
            ('Convertir tr/min en rad/s', 'Convertir une vitesse de rotation fournie en tr/min.', 'ω = 2πN / 60', 'ω : rad/s ; N : tr/min.'),
            ('Convertir rad/s en tr/min', 'Exprimer ω en régime usuel de la machine.', 'N = 60ω / (2π)', 'N : tr/min ; ω : rad/s.'),
            ('Distance parcourue', 'Calculer la distance de roulement pour un angle θ.', 'd = θ × R', 'd : m ; θ : rad ; R : m.'),
            ('Non-glissement', 'Écrire la vitesse nulle du point de contact.', 'v(C) = v(O) − Rω = 0', 'v : m/s ; R : m ; ω : rad/s.'),
        ]),
        Spacer(1, 7),
        Diagram('232', height=142),
        P('<b>Schéma 23.2</b> — Roue de rayon R roulant sur un plan horizontal hachuré. Le centre O possède une vitesse v(O) horizontale tangente au cercle ; ω est représentée par une flèche curviligne autour de O. Le point de contact C est marqué : sa vitesse instantanée est nulle, v(C) = 0. Le rayon R est porté par une flèche de O vers la circonférence.', 'caption'),
        callout('DISTINCTION CRITIQUE — VITESSE ANGULAIRE ET VITESSE LINÉAIRE', 'En rotation pure, <b>ω est identique pour tous les points du solide</b>. La vitesse linéaire dépend de la distance à l’axe : <b>v = rω</b>. Plus un point est loin de l’axe, plus sa vitesse linéaire est grande.', TEAL, PALE),
        Spacer(1, 6),
        callout('POINT DE VIGILANCE — RAYON ET DIAMÈTRE', 'Utiliser le <b>rayon R</b>, non le diamètre D : <b>v = Rω = (D/2)ω</b>. Convertir toujours N en tr/min avec ω = 2πN/60 avant d’appliquer v = Rω.', BROWN, CREAM),
        Spacer(1, 6),
        callout('UNITÉS À SURVEILLER', 'R et d : <b>m</b> ; v : <b>m/s</b> ; ω : <b>rad/s</b> ; α : <b>rad/s²</b> ; θ : <b>rad</b> ; N : <b>tr/min</b>. Le radian est sans dimension, mais il doit être utilisé dans les relations de rotation.', OLIVE, PALE),
        PageBreak(),
    ]

    # Page 60 — mouvements composés
    story += [
        SectionHeader('23C', 'Mouvements composés et systèmes articulés'),
        P('Dans un mécanisme articulé, chaque solide peut avoir son propre mouvement. La composition des vitesses et la recherche du centre instantané de rotation permettent d’analyser le mouvement plan.'),
        formula_table([
            ('Composer les vitesses', 'Relier la vitesse absolue d’un point à son mouvement relatif et d’entraînement.', 'v(A/Sol) = v(A/Pièce) + v(Pièce/Sol)', 'Toutes les vitesses : m/s.'),
            ('Vitesse depuis le CIR', 'Calculer la vitesse d’un point M depuis le centre instantané de rotation.', 'v(M) = ω × distance(CIR, M)', 'v : m/s ; ω : rad/s ; distance : m.'),
            ('Condition du CIR', 'Repérer le point dont la vitesse instantanée est nulle.', 'v(CIR) = 0', 'Coordonnées du CIR : m ; vitesse : m/s.'),
            ('Géométrie bielle-manivelle', 'Relier la position du piston à la position de la manivelle.', 'x = r cosθ + L cosφ ; sinφ = (r/L) sinθ', 'x, r, L : m ; θ, φ : rad.'),
        ]),
        Spacer(1, 5),
        P('<b>Centre instantané de rotation (CIR)</b> — En mouvement plan, si ω ≠ 0, le CIR est le point de vitesse nulle à l’instant considéré. La vitesse de tout point M est perpendiculaire à la ligne CIR–M et sa norme vaut v(M) = ω × CIR–M.', 'body_dark'),
        Diagram('233', height=150),
        P('<b>Schéma 23.3</b> — Système bielle-manivelle. La manivelle OA, de longueur r, tourne autour du point fixe O. La bielle AB, de longueur L, relie le pivot A au pivot B du piston. Le piston coulisse horizontalement dans sa glissière. La rotation de la manivelle est indiquée par une flèche curviligne ; la translation du piston par une double flèche horizontale. La bielle présente un mouvement plan complexe : translation et rotation.', 'caption'),
        callout('POINT DE VIGILANCE — COMPOSITION DES VITESSES', 'Choisir un repère et des indices de référentiel avant d’additionner les vecteurs. Ne pas additionner des normes lorsque les directions diffèrent : composer les <b>vecteurs vitesse</b>.', BROWN, CREAM),
        PageBreak(),
    ]

    # Page 61 — transmission
    story += [
        SectionHeader('23D', 'Transmission de mouvement : engrenages et poulies'),
        P('Les transmissions par engrenages ou poulies-courroie appliquent directement les relations de roulement sans glissement. Le rapport de réduction relie les vitesses d’entrée et de sortie.'),
        formula_table([
            ('Calculer le rapport de réduction', 'Relier les vitesses de rotation et les nombres de dents.', 'r = ω<sub>sortie</sub> / ω<sub>entrée</sub> = N<sub>sortie</sub> / N<sub>entrée</sub> = Z<sub>entrée</sub> / Z<sub>sortie</sub>', 'r : sans unité ; ω : rad/s ou N : tr/min ; Z : sans unité. En valeur absolue.'),
            ('Engrenages extérieurs', 'Déterminer la vitesse et le sens de rotation de la roue menée.', 'ω₂ / ω₁ = −Z₁ / Z₂', 'ω : rad/s ; Z : sans unité. Le signe négatif indique le sens inverse.'),
            ('Couple transmis', 'Calculer le couple de sortie en l’absence de frottements.', 'C<sub>sortie</sub> = C<sub>entrée</sub> / r', 'C : N·m ; r : sans unité. Puissance conservée : P = Cω, P : W.'),
            ('Poulies-courroie', 'Relier les vitesses angulaires sans glissement de courroie.', 'v<sub>courroie</sub> = R₁ω₁ = R₂ω₂', 'v : m/s ; R : m ; ω : rad/s.'),
            ('Rapport poulies', 'Calculer le rapport de diamètres ou de rayons.', 'ω₂ / ω₁ = R₁ / R₂ = D₁ / D₂', 'ω : rad/s ; R, D : m.'),
        ]),
        Spacer(1, 7),
        Diagram('234', height=150),
        P('<b>Schéma 23.4</b> — Train d’engrenages simple à deux roues extérieures en contact. Les cercles de denture sont en trait plein et les cercles primitifs en pointillés ; les flèches curvilignes montrent des sens de rotation opposés. Les repères Z₁ et Z₂ désignent les nombres de dents ; ω₁ et ω₂ les vitesses angulaires. À droite sont rappelées les relations de poulies-courroie sans glissement.', 'caption'),
        callout('POINT DE VIGILANCE — SENS ET UNITÉS DE TRANSMISSION', 'Pour deux engrenages extérieurs, les sens de rotation sont <b>inversés</b> : conserver le signe négatif dans ω₂/ω₁ = −Z₁/Z₂. Convertir les tr/min en rad/s si les autres grandeurs sont en unités SI.', BROWN, CREAM),
        Spacer(1, 6),
        callout('MÉTHODE DE RÉSOLUTION', 'Identifier le solide et la liaison → compter les DDL → choisir le modèle de non-glissement → composer les vitesses ou localiser le CIR → appliquer le rapport de transmission → vérifier les unités et le sens de rotation.', TEAL, PALE),
    ]

    doc.build(story)


def merge_with_source(chapter_path, source_path, output_path):
    writer = PdfWriter()
    for page in PdfReader(source_path).pages:
        writer.add_page(page)
    for page in PdfReader(chapter_path).pages:
        writer.add_page(page)
    with open(output_path, 'wb') as f:
        writer.write(f)


if __name__ == '__main__':
    os.makedirs(os.path.dirname(os.path.abspath(OUT_PDF)), exist_ok=True)
    build_chapter(OUT_PDF)
    print('PDF written:', OUT_PDF)
    source = os.environ.get('PDF_22_SOURCE')
    if source:
        os.makedirs(os.path.dirname(os.path.abspath(MERGED_OUT_PDF)), exist_ok=True)
        merge_with_source(OUT_PDF, source, MERGED_OUT_PDF)
        print('Merged PDF written:', MERGED_OUT_PDF)
