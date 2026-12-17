from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


OUT_DIR = Path(__file__).resolve().parent
WIDTH, HEIGHT = 2480, 3508
BACKGROUND = "white"
TEXT = "#17202A"
ACCENT = "#7A1F1F"


def font(path_candidates, size):
    for path in path_candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


regular = font(
    ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
    56,
)
bold = font(
    ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
    64,
)
title_font = font(
    ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
    82,
)
small = font(
    ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
    46,
)

image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
draw = ImageDraw.Draw(image)

margin = 220
draw.rectangle(
    (margin - 35, 170, WIDTH - margin + 35, HEIGHT - 170),
    outline=ACCENT,
    width=6,
)


def text(value, y, active_font=regular, fill=TEXT, center=False):
    if center:
        box = draw.textbbox((0, 0), value, font=active_font)
        x = (WIDTH - (box[2] - box[0])) // 2
    else:
        x = margin
    draw.text((x, y), value, font=active_font, fill=fill)


def wrapped_text(value, y, active_font=regular, fill=TEXT, max_width=None):
    max_width = max_width or WIDTH - 2 * margin
    lines = []
    current = ""
    for word in value.split():
        candidate = f"{current} {word}".strip()
        if current and draw.textbbox((0, 0), candidate, font=active_font)[2] > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    for line in lines:
        text(line, y, active_font, fill)
        y += 90


text("ПАМЯТКА О КОНФИДЕНЦИАЛЬНОСТИ", 260, title_font, ACCENT, True)
draw.line((margin, 390, WIDTH - margin, 390), fill=ACCENT, width=4)

text("Настоящим подтверждается обязательство не разглашать", 520)
text("информацию, полученную через Telegram-бот.", 610)

text("1. К конфиденциальной информации относится:", 780, bold)
text("все данные, сообщения, ответы бота, документы,", 880)
text("списки, настройки и иные сведения, полученные", 970)
text("при использовании Telegram-бота.", 1060)

text("2. Получатель обязуется:", 1240, bold)
text("• не передавать информацию третьим лицам;", 1340)
text("• не публиковать и не распространять её;", 1430)
text("• не копировать сведения без разрешения;", 1520)
text("• использовать данные только в служебных целях;", 1610)
text("• принимать меры для предотвращения утечки данных.", 1700)

wrapped_text(
    "3. Разглашение информации может повлечь ответственность "
    "в соответствии с действующим законодательством.",
    1880,
)

text("Настоящая памятка действует для всей информации, полученной", 2200)
text("через Telegram-бота, до момента официального разрешения", 2290)
text("на её разглашение.", 2380)

text("Дата: «____» __________________ 20____ г.", 2680)

text("Подпись получателя: _______________________________", 2780)
text("Ф.И.О.: ____________________________________________", 2880)

draw.ellipse((1600, 2850, 2180, 3250), outline=ACCENT, width=8)
draw.ellipse((1640, 2890, 2140, 3210), outline=ACCENT, width=3)
draw.text((1810, 2995), "М.П.", font=bold, fill=ACCENT)

text("Печать и подпись подтверждают ознакомление", 3260, small, fill="#555555", center=True)

png_path = OUT_DIR / "dokument-konfidentsialnost.png"
pdf_path = OUT_DIR / "dokument-konfidentsialnost.pdf"
image.save(png_path, quality=95)
image.save(pdf_path, "PDF", resolution=300)

print(png_path)
print(pdf_path)
