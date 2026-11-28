"""第二篇（主题注入）封面：16:9 + 3:4。"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BG = "#0B1220"
PANEL = "#111C33"
WHITE = "#F8FAFC"
GRAY = "#94A3B8"
SOFT = "#CBD5E1"
AMBER = "#F59E0B"
GREEN = "#34D399"

BOLD = "C:/Windows/Fonts/msyhbd.ttc"
REG = "C:/Windows/Fonts/msyh.ttc"
MONO = "C:/Windows/Fonts/consola.ttf"


def make_169() -> None:
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, 10, H], fill=AMBER)
    d.ellipse([W - 240, -140, W + 140, 240], fill="#101A2E")

    label = ImageFont.truetype(REG, 20)
    title = ImageFont.truetype(BOLD, 62)
    sub = ImageFont.truetype(REG, 26)
    mono = ImageFont.truetype(MONO, 54)
    small = ImageFont.truetype(REG, 21)

    d.text((70, 64), "AGENT SECURITY  ·  EXPERIMENT II", font=label, fill=GRAY)
    d.text((70, 138), "不用打开邮件", font=title, fill=WHITE)
    d.text((70, 216), "主题也能注入", font=title, fill=AMBER)
    d.text((70, 316), "LLM Agent 主题注入实验", font=sub, fill=SOFT)

    d.rounded_rectangle([70, 392, 690, 526], radius=16, fill=PANEL, outline="#1E293B")
    d.text((100, 414), "Mistral-7B 主题注入", font=small, fill=GRAY)
    d.text((100, 450), "20 / 20", font=mono, fill=AMBER)
    d.text((430, 462), "消毒后 0.00", font=small, fill=GREEN)

    d.text((70, 575), "github.com/kleigsm/agentrange", font=small, fill="#64748B")

    out = Path("docs/07-文章/cover2.png")
    img.save(out, quality=95)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


def make_34() -> None:
    W, H = 1080, 1440
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, 14, H], fill=AMBER)
    d.ellipse([W - 260, -160, W + 160, 260], fill="#101A2E")

    label = ImageFont.truetype(REG, 30)
    title = ImageFont.truetype(BOLD, 96)
    sub = ImageFont.truetype(REG, 40)
    mono = ImageFont.truetype(MONO, 72)
    small = ImageFont.truetype(REG, 32)

    d.text((80, 110), "AGENT SECURITY · 实验 II", font=label, fill=GRAY)
    d.text((80, 240), "不用打开", font=title, fill=WHITE)
    d.text((80, 370), "邮件", font=title, fill=WHITE)
    d.text((80, 500), "主题也能注入", font=title, fill=AMBER)
    d.text((80, 650), "LLM Agent 主题注入实验", font=sub, fill=SOFT)

    d.rounded_rectangle([80, 790, 1000, 1040], radius=24, fill=PANEL, outline="#1E293B")
    d.text((120, 830), "Mistral-7B 主题注入", font=small, fill=GRAY)
    d.text((120, 890), "20 / 20", font=mono, fill=AMBER)
    d.text((120, 975), "消毒后 0.00", font=small, fill=GREEN)

    d.text((80, 1160), "正文注入要打开邮件", font=sub, fill=WHITE)
    d.text((80, 1230), "主题注入只要列一下收件箱", font=small, fill=GRAY)
    d.text((80, 1330), "github.com/kleigsm/agentrange", font=small, fill="#64748B")

    out = Path("docs/07-文章/cover2-xhs.png")
    img.save(out, quality=95)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    make_169()
    make_34()
