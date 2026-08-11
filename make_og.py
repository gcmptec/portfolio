# ponytail: one-shot generator, rerun by hand if the copy changes
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG, FG, MUTED, GREEN = "#0d0e11", "#eceef2", "#5f6472", "#00b86b"
F = "C:/Windows/Fonts/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


bold, reg, mono = font("segoeuib.ttf", 64), font("segoeui.ttf", 30), font("consola.ttf", 26)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 6, H], fill=GREEN)                      # left accent bar

y = 150
for line in ["I build AI systems that", "survive contact with production."]:
    d.text((80, y), line, font=bold, fill=FG)
    y += 82

d.text((80, y + 40), "Didintle Motshubi", font=reg, fill=FG)
d.text((80, y + 88), "Production AI systems, agent infrastructure, integrations", font=reg, fill=MUTED)
d.text((80, H - 80), "didintle.dev", font=mono, fill=GREEN)

img.save("C:/Users/didin/Work/portfolio-site/og.png", optimize=True)
print("wrote og.png", img.size)
