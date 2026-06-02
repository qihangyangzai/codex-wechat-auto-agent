from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "generated-cards"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1536, 2048

FONT_REG = "/System/Library/Fonts/Hiragino Sans GB.ttc"
FONT_BOLD = "/System/Library/Fonts/STHeiti Medium.ttc"
FONT_LIGHT = "/System/Library/Fonts/STHeiti Light.ttc"


def font(size, bold=False, light=False):
    path = FONT_BOLD if bold else FONT_LIGHT if light else FONT_REG
    return ImageFont.truetype(path, size=size)


def rounded_rect(draw, xy, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def gradient_bg(top, bottom):
    img = Image.new("RGB", (W, H), top)
    px = img.load()
    for y in range(H):
        t = y / (H - 1)
        ease = t * t * (3 - 2 * t)
        c = tuple(round(top[i] * (1 - ease) + bottom[i] * ease) for i in range(3))
        for x in range(W):
            px[x, y] = c
    return img


def text_width(draw, text, f):
    return draw.textbbox((0, 0), text, font=f)[2]


def wrap_text(draw, text, f, max_width):
    lines = []
    for block in text.split("\n"):
        if not block:
            lines.append("")
            continue
        line = ""
        for ch in block:
            trial = line + ch
            if text_width(draw, trial, f) <= max_width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = ch
        if line:
            lines.append(line)
    return lines


def draw_wrapped(draw, text, xy, f, fill, max_width, line_gap=18, anchor=None):
    x, y = xy
    lines = wrap_text(draw, text, f, max_width)
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=f)
        lh = bbox[3] - bbox[1]
        dx = 0
        if anchor == "center":
            dx = (max_width - (bbox[2] - bbox[0])) / 2
        draw.text((x + dx, y), line, font=f, fill=fill)
        y += lh + line_gap
    return y


def draw_grid(draw, color=(255, 255, 255, 22)):
    for x in range(96, W, 96):
        draw.line((x, 0, x, H), fill=color, width=1)
    for y in range(96, H, 96):
        draw.line((0, y, W, y), fill=color, width=1)


def draw_common(card_no, label):
    img = gradient_bg((16, 27, 32), (236, 232, 218))
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    draw_grid(d)
    d.ellipse((980, -180, 1730, 570), fill=(31, 145, 132, 56))
    d.ellipse((-220, 1420, 620, 2260), fill=(225, 94, 72, 46))
    d.rectangle((0, 0, W, H), fill=(0, 0, 0, 18))
    img = Image.alpha_composite(img.convert("RGBA"), overlay)
    d = ImageDraw.Draw(img)
    d.text((112, 96), f"0{card_no}/05", font=font(38, bold=True), fill=(236, 232, 218, 230))
    pill_w = text_width(d, label, font(34, bold=True)) + 52
    rounded_rect(d, (W - 112 - pill_w, 84, W - 112, 146), 31, fill=(236, 232, 218, 230))
    d.text((W - 112 - pill_w + 26, 97), label, font=font(34, bold=True), fill=(19, 39, 42, 255))
    return img, d


def card_1():
    img, d = draw_common(1, "Codex 订阅")
    d.text((112, 390), "80元", font=font(180, bold=True), fill=(255, 230, 108, 255))
    d.text((112, 586), "Codex充值", font=font(132, bold=True), fill=(255, 255, 246, 255))
    d.text((112, 738), "靠谱吗？", font=font(150, bold=True), fill=(255, 255, 246, 255))
    rounded_rect(d, (112, 1008, 1424, 1294), 42, fill=(255, 255, 246, 232))
    draw_wrapped(
        d,
        "便宜的不是订阅，\n而是风险被你提前买走了。",
        (174, 1078),
        font(56, bold=True),
        (22, 40, 42, 255),
        1188,
        line_gap=22,
    )
    d.line((112, 1536, 1424, 1536), fill=(20, 41, 44, 130), width=3)
    d.text((112, 1600), "先别急着冲。", font=font(72, bold=True), fill=(20, 41, 44, 255))
    d.text((112, 1698), "这篇只讲判断，不教绕区。", font=font(44, bold=True), fill=(20, 41, 44, 225))
    return img


def card_2():
    img, d = draw_common(2, "为什么诱人")
    d.text((112, 340), "它为什么", font=font(118, bold=True), fill=(255, 255, 246, 255))
    d.text((112, 480), "看起来很香？", font=font(118, bold=True), fill=(255, 230, 108, 255))
    y = 760
    for title, body in [
        ("正常订阅有成本", "突然有人说低价开通，第一反应当然是：能省就省。"),
        ("低价不是凭空来的", "背后通常叠着地区价差、支付方式、账号环境和代操作链路。"),
    ]:
        rounded_rect(d, (112, y, 1424, y + 330), 38, fill=(255, 255, 246, 230))
        d.text((172, y + 52), title, font=font(54, bold=True), fill=(20, 41, 44, 255))
        draw_wrapped(d, body, (172, y + 135), font(42), (52, 65, 65, 255), 1188, line_gap=16)
        y += 390
    d.text((112, 1700), "问题不是它便宜。", font=font(58, bold=True), fill=(20, 41, 44, 255))
    d.text((112, 1780), "问题是便宜从哪里来。", font=font(58, bold=True), fill=(20, 41, 44, 255))
    return img


def card_3():
    img, d = draw_common(3, "真正风险")
    d.text((112, 330), "你交出去的", font=font(116, bold=True), fill=(255, 255, 246, 255))
    d.text((112, 470), "可能不只是钱", font=font(116, bold=True), fill=(255, 230, 108, 255))
    items = ["账号权限", "支付链路", "订阅稳定性", "售后解释权", "长期工作流"]
    x, y = 112, 760
    for i, item in enumerate(items):
        col = i % 2
        row = i // 2
        bx = x + col * 664
        by = y + row * 216
        rounded_rect(d, (bx, by, bx + 604, by + 158), 34, fill=(255, 255, 246, 232))
        d.text((bx + 46, by + 45), item, font=font(54, bold=True), fill=(20, 41, 44, 255))
    rounded_rect(d, (112, 1532, 1424, 1778), 42, fill=(225, 94, 72, 226))
    draw_wrapped(
        d,
        "“当时成功”不等于“长期稳定”。",
        (174, 1600),
        font(58, bold=True),
        (255, 255, 246, 255),
        1188,
        line_gap=20,
    )
    return img


def card_4():
    img, d = draw_common(4, "先问三句")
    d.text((112, 330), "冲之前", font=font(126, bold=True), fill=(255, 255, 246, 255))
    d.text((112, 480), "先问清楚", font=font(126, bold=True), fill=(255, 230, 108, 255))
    questions = [
        "订阅异常，谁负责？",
        "账号受限，能恢复吗？",
        "你敢把长期工作流放上去吗？",
    ]
    y = 780
    for idx, q in enumerate(questions, 1):
        rounded_rect(d, (112, y, 1424, y + 250), 38, fill=(255, 255, 246, 232))
        d.ellipse((172, y + 64, 292, y + 184), fill=(31, 145, 132, 255))
        d.text((209, y + 89), str(idx), font=font(52, bold=True), fill=(255, 255, 246, 255))
        draw_wrapped(d, q, (332, y + 76), font(58, bold=True), (20, 41, 44, 255), 960, line_gap=16)
        y += 310
    d.text((112, 1780), "答不上来，就别拿主账号试。", font=font(50, bold=True), fill=(255, 255, 246, 255))
    return img


def card_5():
    img, d = draw_common(5, "我的结论")
    d.text((112, 330), "可以看", font=font(128, bold=True), fill=(255, 255, 246, 255))
    d.text((112, 486), "但别急着冲", font=font(128, bold=True), fill=(255, 230, 108, 255))
    rounded_rect(d, (112, 758, 1424, 1090), 42, fill=(255, 255, 246, 235))
    draw_wrapped(
        d,
        "小号尝鲜，风险还能控制。\n主力项目，优先要稳定可追踪。",
        (174, 840),
        font(54, bold=True),
        (20, 41, 44, 255),
        1188,
        line_gap=22,
    )
    d.text((112, 1280), "AI 工具真正省钱的方式，", font=font(56, bold=True), fill=(255, 255, 246, 255))
    d.text((112, 1360), "不是把订阅费压到最低。", font=font(56, bold=True), fill=(255, 255, 246, 255))
    d.text((112, 1480), "而是少返工、少踩坑、多产出。", font=font(56, bold=True), fill=(255, 230, 108, 255))
    rounded_rect(d, (112, 1712, 1424, 1848), 36, fill=(20, 41, 44, 220), outline=(255, 255, 246, 90), width=2)
    d.text((174, 1751), "80元省下的，可能只是最不值钱的那部分。", font=font(42, bold=True), fill=(255, 255, 246, 255))
    return img


cards = [card_1, card_2, card_3, card_4, card_5]
for i, make in enumerate(cards, 1):
    img = make().convert("RGB")
    path = OUT / f"card-{i:02d}.png"
    img.save(path, quality=96)
    print(path)
