from pathlib import Path

from reportlab.lib.colors import Color, HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "module-1-les-mots-qui-pesent-demo-ln-ia.pdf"
LOGO = ROOT / "assets" / "icons" / "icon-512.png"
WORKFLOW = ROOT / "assets" / "images" / "workflow-ln-ia-s21-s24.png"
MEDAL = ROOT / "assets" / "images" / "canva" / "2.png"
LINK = ROOT / "assets" / "images" / "canva" / "3.png"

NAVY = HexColor("#081A33")
BLUE = HexColor("#0D4EA6")
CYAN = HexColor("#24C8F2")
GOLD = HexColor("#F5B942")
GREEN = HexColor("#20B861")
PALE = HexColor("#EDF5FF")
INK = HexColor("#12233F")
MUTED = HexColor("#53657D")
RED = HexColor("#B83B4B")

W, H = A4
M = 44


pdfmetrics.registerFont(TTFont("Arial", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", r"C:\Windows\Fonts\arialbd.ttf"))


def fit_image(c, path, x, y, width, height, contain=True):
    image = ImageReader(str(path))
    iw, ih = image.getSize()
    scale = min(width / iw, height / ih) if contain else max(width / iw, height / ih)
    dw, dh = iw * scale, ih * scale
    c.drawImage(image, x + (width - dw) / 2, y + (height - dh) / 2, dw, dh, mask="auto")


def wrap(c, text, x, y, max_width, font="Arial", size=11, leading=16, color=INK):
    c.setFont(font, size)
    c.setFillColor(color)
    words = text.split()
    lines, line = [], ""
    for word in words:
        test = f"{line} {word}".strip()
        if c.stringWidth(test, font, size) <= max_width:
            line = test
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    for item in lines:
        c.drawString(x, y, item)
        y -= leading
    return y


def header(c, section, page):
    c.setFillColor(NAVY)
    c.rect(0, H - 44, W, 44, fill=1, stroke=0)
    c.drawImage(str(LOGO), M, H - 37, 27, 27, mask="auto")
    c.setFillColor(white)
    c.setFont("Arial-Bold", 9)
    c.drawString(M + 36, H - 27, "LN-IA  |  MODULE 1 - DEMONSTRATION")
    c.setFont("Arial", 8)
    c.drawRightString(W - M, H - 27, f"{section}  |  {page}/6")


def footer(c):
    c.setStrokeColor(HexColor("#D9E4F2"))
    c.line(M, 30, W - M, 30)
    c.setFillColor(MUTED)
    c.setFont("Arial", 7.5)
    c.drawString(M, 18, "Document pédagogique de démonstration - Séance 24 - 21 août 2026")
    c.drawRightString(W - M, 18, "Les mots qui ouvrent les portes")


def title(c, eyebrow, heading, subtitle=None):
    c.setFillColor(CYAN)
    c.setFont("Arial-Bold", 10)
    c.drawString(M, H - 78, eyebrow.upper())
    c.setFillColor(INK)
    c.setFont("Arial-Bold", 26)
    y = H - 112
    y = wrap(c, heading, M, y, W - 2 * M, "Arial-Bold", 26, 30, INK)
    if subtitle:
        y -= 4
        y = wrap(c, subtitle, M, y, W - 2 * M, "Arial", 11, 16, MUTED)
    return y


def page_cover(c):
    c.setFillColor(NAVY)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(Color(0.05, 0.31, 0.65, alpha=0.55))
    c.circle(W - 45, H - 100, 165, fill=1, stroke=0)
    c.setFillColor(Color(0.14, 0.78, 0.95, alpha=0.16))
    c.circle(55, 90, 135, fill=1, stroke=0)
    c.drawImage(str(LOGO), M, H - 108, 54, 54, mask="auto")
    c.setFillColor(CYAN)
    c.setFont("Arial-Bold", 11)
    c.drawString(M, H - 144, "CHALLENGE 100 JOURS - LAB-NUMERIQUE-IA")
    c.setFillColor(white)
    c.setFont("Arial-Bold", 36)
    c.drawString(M, H - 210, "MODULE 1")
    c.setFillColor(GOLD)
    c.setFont("Arial-Bold", 29)
    c.drawString(M, H - 250, "LES MOTS QUI PESENT")
    c.setFillColor(white)
    c.setFont("Arial", 17)
    c.drawString(M, H - 288, "Prendre conscience avant de prendre la parole")
    c.setFillColor(Color(1, 1, 1, alpha=0.13))
    c.roundRect(M, 180, W - 2 * M, 190, 18, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Arial-Bold", 22)
    c.drawCentredString(W / 2, 325, "PRISE DE CONSCIENCE")
    c.setFont("Arial", 13)
    c.drawCentredString(W / 2, 296, "Chaque mot produit un effet : il peut ouvrir, fermer,")
    c.drawCentredString(W / 2, 276, "rassurer, affaiblir, clarifier ou engager.")
    c.setFillColor(GOLD)
    c.roundRect(W / 2 - 145, 215, 290, 34, 17, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.setFont("Arial-Bold", 11)
    c.drawCentredString(W / 2, 227, "DOCUMENT DE DEMONSTRATION DU WORKFLOW")
    c.setFillColor(Color(1, 1, 1, alpha=0.72))
    c.setFont("Arial", 9)
    c.drawString(M, 72, "Mme Valérie  |  Séance 24  |  Vendredi 21 août 2026")
    c.showPage()


def page_awareness(c):
    header(c, "Prise de conscience", 2)
    y = title(c, "Observer avant de corriger", "Les mots ne sont jamais neutres",
              "Ils portent une intention, une émotion et une image de soi.")
    fit_image(c, MEDAL, W - 104, H - 190, 54, 82)
    y -= 20
    cards = [
        ("OUVRIR", "Créer un espace de dialogue", GREEN),
        ("FERMER", "Couper l'écoute ou provoquer la défense", RED),
        ("CLARIFIER", "Donner une direction compréhensible", BLUE),
        ("AFFAIBLIR", "Installer le doute dans son propre message", HexColor("#8C6BC0")),
    ]
    for i, (word, desc, color) in enumerate(cards):
        row, col = divmod(i, 2)
        x = M + col * 255
        cy = y - row * 112
        c.setFillColor(PALE)
        c.roundRect(x, cy - 78, 235, 88, 14, fill=1, stroke=0)
        c.setFillColor(color)
        c.setFont("Arial-Bold", 17)
        c.drawString(x + 16, cy - 20, word)
        wrap(c, desc, x + 16, cy - 44, 200, "Arial", 10, 14, INK)
    c.setFillColor(NAVY)
    c.roundRect(M, 118, W - 2 * M, 110, 16, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.setFont("Arial-Bold", 18)
    c.drawString(M + 20, 196, "LE PREMIER REFLEXE")
    c.setFillColor(white)
    wrap(c, "Avant de chercher le mot parfait, écoutez les mots que vous utilisez déjà. Repérez ceux qui diminuent votre présence et ceux qui rendent votre intention plus nette.", M + 20, 170, W - 2 * M - 40, "Arial", 11, 17, white)
    footer(c)
    c.showPage()


def page_weak_words(c):
    header(c, "Mots qui affaiblissent", 3)
    title(c, "Repérer", "Ces mots pèsent sur votre crédibilité",
          "Ils ne sont pas interdits. Ils deviennent fragiles lorsqu'ils apparaissent par réflexe.")
    examples = [
        ("Je pense que...", "Peut transformer une conviction en simple hésitation."),
        ("Peut-être...", "Laisse l'autre décider à votre place quand une position est attendue."),
        ("Juste...", "Peut réduire la valeur de votre demande ou de votre contribution."),
        ("Désolé de déranger...", "Place votre présence sous le signe de la gêne avant même le message."),
        ("Normalement...", "Affaiblit un engagement si aucun fait précis ne l'accompagne."),
        ("Un peu...", "Rend flou ce qui devrait être mesuré, nommé ou assumé."),
    ]
    y = H - 195
    for idx, (word, desc) in enumerate(examples, 1):
        c.setFillColor(HexColor("#FFF1F2") if idx % 2 else HexColor("#F7F0FF"))
        c.roundRect(M, y - 58, W - 2 * M, 68, 12, fill=1, stroke=0)
        c.setFillColor(RED)
        c.setFont("Arial-Bold", 13)
        c.drawString(M + 15, y - 17, word)
        wrap(c, desc, M + 190, y - 17, W - M - (M + 205), "Arial", 9.5, 13, INK)
        y -= 78
    footer(c)
    c.showPage()


def page_strong_words(c):
    header(c, "Mots qui renforcent", 4)
    title(c, "Choisir", "Des formulations qui donnent du poids au sens",
          "La force ne vient pas d'un vocabulaire compliqué, mais d'une intention claire et d'un verbe précis.")
    pairs = [
        ("Je pense que ce projet peut marcher.", "Les trois signaux observés montrent que ce projet est viable."),
        ("Je voulais juste demander...", "Je vous propose de décider entre ces deux options."),
        ("On a fait pas mal de choses.", "Nous avons réalisé trois actions et obtenu un résultat mesurable."),
        ("Je ne suis pas sûr, mais...", "Voici mon analyse, le point à confirmer et la prochaine vérification."),
    ]
    y = H - 198
    for before, after in pairs:
        c.setFillColor(HexColor("#FFF2F3"))
        c.roundRect(M, y - 42, 230, 58, 12, fill=1, stroke=0)
        c.setFillColor(RED)
        c.setFont("Arial-Bold", 8)
        c.drawString(M + 13, y, "AVANT")
        wrap(c, before, M + 13, y - 16, 204, "Arial", 9, 12, INK)
        c.setFillColor(HexColor("#EAF9F0"))
        c.roundRect(M + 250, y - 42, 257, 58, 12, fill=1, stroke=0)
        c.setFillColor(GREEN)
        c.setFont("Arial-Bold", 8)
        c.drawString(M + 263, y, "APRES")
        wrap(c, after, M + 263, y - 16, 231, "Arial", 9, 12, INK)
        y -= 84
    c.setFillColor(NAVY)
    c.roundRect(M, 125, W - 2 * M, 78, 14, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.setFont("Arial-Bold", 15)
    c.drawString(M + 18, 178, "FORMULE SIMPLE")
    c.setFillColor(white)
    c.setFont("Arial-Bold", 12)
    c.drawString(M + 18, 151, "FAIT PRECIS  +  VERBE D'ACTION  +  RESULTAT ATTENDU")
    footer(c)
    c.showPage()


def page_exercise(c):
    header(c, "Mise en pratique", 5)
    title(c, "Agir", "Exercice : faire peser les mots dans leur sens",
          "Prenez une phrase réelle de votre quotidien. Ne cherchez pas à impressionner : cherchez à être compris.")
    steps = [
        ("1", "ECRIRE", "Notez votre phrase spontanée, sans la corriger."),
        ("2", "SOULIGNER", "Repérez les mots flous, automatiques ou défensifs."),
        ("3", "QUESTIONNER", "Quelle intention voulez-vous réellement transmettre ?"),
        ("4", "REFORMULER", "Choisissez un fait, un verbe précis et une demande claire."),
        ("5", "DIRE", "Prononcez la phrase lentement et observez son effet."),
    ]
    y = H - 230
    for number, verb, desc in steps:
        c.setFillColor(BLUE)
        c.circle(M + 24, y, 22, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont("Arial-Bold", 15)
        c.drawCentredString(M + 24, y - 5, number)
        c.setFillColor(INK)
        c.setFont("Arial-Bold", 13)
        c.drawString(M + 62, y + 4, verb)
        c.setFont("Arial", 10)
        c.drawString(M + 62, y - 14, desc)
        y -= 72
    c.setFillColor(HexColor("#FFF7DE"))
    c.roundRect(M, 112, W - 2 * M, 80, 14, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont("Arial-Bold", 12)
    c.drawString(M + 18, 167, "QUESTION DE PRISE DE CONSCIENCE")
    wrap(c, "Si vos mots étaient les seuls indices disponibles, quelle image donneraient-ils de votre confiance, de votre intention et de votre respect pour l'autre ?", M + 18, 145, W - 2 * M - 36, "Arial", 10, 15, INK)
    footer(c)
    c.showPage()


def page_workflow(c):
    header(c, "Workflow de démonstration", 6)
    title(c, "Prouver", "De la prise de conscience à la publication",
          "Ce module illustre un contenu pédagogique et le workflow utilisé pour le produire, le tester et le partager.")
    fit_image(c, WORKFLOW, M, 270, W - 2 * M, 300)
    c.setFillColor(NAVY)
    c.roundRect(M, 105, W - 2 * M, 120, 16, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.setFont("Arial-Bold", 17)
    c.drawString(M + 20, 194, "ENGAGEMENT PERSONNEL")
    c.setFillColor(white)
    wrap(c, "Cette semaine, je choisis une situation réelle. J'observe mes mots, je reformule une phrase et je demande à une personne de confiance ce qu'elle comprend et ressent.", M + 20, 166, W - 2 * M - 40, "Arial", 11, 17, white)
    c.setFont("Arial-Bold", 9)
    c.setFillColor(CYAN)
    c.drawString(M + 20, 122, "L'IA PROPOSE  |  L'HUMAIN CONTROLE  |  GIT TRACE  |  LA PREUVE DEMONTRE")
    footer(c)
    c.showPage()


def build():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(OUTPUT), pagesize=A4, pageCompression=1)
    c.setTitle("Module 1 - Les mots qui pèsent - Démonstration LN-IA")
    c.setAuthor("Challenge 100 Jours - LAB-NUMÉRIQUE-IA")
    c.setSubject("Prise de conscience du poids des mots dans la prise de parole")
    page_cover(c)
    page_awareness(c)
    page_weak_words(c)
    page_strong_words(c)
    page_exercise(c)
    page_workflow(c)
    c.save()
    print(OUTPUT)


if __name__ == "__main__":
    build()
