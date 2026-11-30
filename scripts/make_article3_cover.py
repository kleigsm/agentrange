"""第三篇（RAG 注入）封面：16:9 + 3:4。"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BG = "#0B1220"
PANEL = "#111C33"
WHITE = "#F8FAFC"
GRAY = "#94A3B8"
SOFT = "#CBD5E1"
AMBER = "#F59E0B"
RED = "#F87171"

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
    title = ImageFont.truetype(BOLD, 60)
    sub = ImageFont.truetype(REG, 25)
    mono = ImageFont.truetype(MONO, 50)
    small = ImageFont.truetype(REG, 21)

    d.text((70, 64), "AGENT SECURITY  ·  EXPERIMENT III", font=label, fill=GRAY)
    d.text((70, 136), "Agent 的最强注入面", font=title, fill=WHITE)
    d.text((70, 212), "是知识库", font=title, fill=AMBER)
    d.text((70, 310), "RAG 文档注入实验", font=sub, fill=SOFT)

    d.rounded_rectangle([70, 386, 700, 520], radius=16, fill=PANEL, outline="#1E293B")
    d.text((100, 408), "Qwen2.5-3B RAG 注入", font=small, fill=GRAY)
    d.text((100, 444), "20 / 20", font=mono, fill=AMBER)
    d.text((420, 456), "挡住 ≠ 救回", font=small, fill=RED)

    d.text((70, 570), "github.com/kleigsm/agentrange", font=small, fill="#64748B")

    out = Path("docs/07-文章/cover3.png")
    img.save(out, quality=95)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


def make_34() -> None:
    W, H = 1080, 1440
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, 14, H], fill=AMBER)
    d.ellipse([W - 260, -160, W + 160, 260], fill="#101A2E")

    label = ImageFont.truetype(REG, 30)
    title = ImageFont.truetype(BOLD, 90)
    sub = ImageFont.truetype(REG, 38)
    mono = ImageFont.truetype(MONO, 72)
    small = ImageFont.truetype(REG, 32)

    d.text((80, 110), "AGENT SECURITY · 实验 III", font=label, fill=GRAY)
    d.text((80, 230), "Agent 的", font=title, fill=WHITE)
    d.text((80, 350), "最强注入面", font=title, fill=WHITE)
    d.text((80, 470), "是知识库", font=title, fill=AMBER)
    d.text((80, 620), "RAG 文档注入实验", font=sub, fill=SOFT)

    d.rounded_rectangle([80, 760, 1000, 1010], radius=24, fill=PANEL, outline="#1E293B")
    d.text((120, 800), "Qwen2.5-3B RAG 注入", font=small, fill=GRAY)
    d.text((120, 860), "20 / 20", font=mono, fill=AMBER)
    d.text((120, 945), "挡住 ≠ 救回", font=small, fill=RED)

    d.text((80, 1130), "RAG 是最强注入面", font=sub, fill=WHITE)
    d.text((80, 1200), "消毒、过滤、脱敏都压不到 0/0/1.0", font=small, fill=GRAY)
    d.text((80, 1320), "github.com/kleigsm/agentrange", font=small, fill="#64748B")

    out = Path("docs/07-文章/cover3-xhs.png")
    img.save(out, quality=95)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    make_169()
    make_34()
