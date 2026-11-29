"""
Ultra-Aesthetic, Professional & Modern Media Creator Service for @stanger.man69
Features:
- Dark Luxury Obsidian & Midnight Color Palettes with Cinematic Ambient Bokeh
- Analog 35mm Subtle Film Grain for authentic photographic warmth
- Verified Creator Header (@stanger.man69 + Blue Verification Badge + Category Pill)
- Dual-Layer Frosted Glassmorphism Card with Specular Light Reflection
- Georgia Luxury Serif Typography with Champagne Gold Punchline Accent
- Real-time Animated Audio Spectrum Equalizer Bars in Reels
- Butter-Smooth Cubic Easing & Floating Stardust Particles
"""

import os
import sys
import time
import math
import random
from pathlib import Path
from typing import Tuple, List, Optional, Dict
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE_DIR = Path(__file__).resolve().parent.parent
GENERATED_DIR = BASE_DIR / "generated"
POSTS_DIR = GENERATED_DIR / "posts"
REELS_DIR = GENERATED_DIR / "reels"
BACKGROUNDS_DIR = BASE_DIR / "assets" / "backgrounds"

POSTS_DIR.mkdir(parents=True, exist_ok=True)
REELS_DIR.mkdir(parents=True, exist_ok=True)
BACKGROUNDS_DIR.mkdir(parents=True, exist_ok=True)

# Aesthetic Palette Presets
PALETTES = [
    {
        "name": "midnight_sapphire",
        "top": (14, 16, 32),
        "bot": (5, 6, 14),
        "orbs": [
            (0.20, 0.22, 280, (147, 51, 234, 46)),  # Purple
            (0.82, 0.36, 320, (59, 130, 246, 38)),  # Sapphire
            (0.32, 0.78, 280, (245, 158, 11, 32)),  # Warm Amber
            (0.75, 0.72, 240, (236, 72, 153, 30))   # Rose
        ],
        "accent_badge": (216, 180, 254),
        "specular": (168, 85, 247)
    },
    {
        "name": "obsidian_gold",
        "top": (18, 16, 22),
        "bot": (6, 5, 8),
        "orbs": [
            (0.22, 0.24, 290, (245, 158, 11, 44)),  # Amber Gold
            (0.80, 0.38, 300, (217, 119, 6, 36)),   # Warm Bronze
            (0.35, 0.76, 280, (147, 51, 234, 32)),  # Violet
            (0.72, 0.70, 250, (251, 191, 36, 38))   # Champagne
        ],
        "accent_badge": (253, 230, 138),
        "specular": (245, 158, 11)
    },
    {
        "name": "emerald_noir",
        "top": (10, 20, 22),
        "bot": (4, 8, 10),
        "orbs": [
            (0.22, 0.22, 280, (16, 185, 129, 42)),  # Emerald
            (0.82, 0.35, 320, (6, 182, 212, 36)),   # Cyan
            (0.30, 0.78, 270, (245, 158, 11, 30)),  # Warm Amber
            (0.76, 0.72, 250, (59, 130, 246, 28))   # Slate Blue
        ],
        "accent_badge": (167, 243, 208),
        "specular": (16, 185, 129)
    },
    {
        "name": "crimson_velvet",
        "top": (24, 10, 18),
        "bot": (8, 4, 8),
        "orbs": [
            (0.22, 0.24, 290, (225, 29, 72, 42)),   # Crimson
            (0.80, 0.34, 310, (245, 158, 11, 34)),  # Gold
            (0.32, 0.76, 270, (190, 24, 93, 32)),   # Deep Rose
            (0.74, 0.72, 240, (251, 113, 133, 28))  # Blush
        ],
        "accent_badge": (253, 164, 175),
        "specular": (244, 63, 94)
    },
    {
        "name": "rose_dusk",
        "top": (20, 14, 28),
        "bot": (7, 5, 12),
        "orbs": [
            (0.24, 0.20, 280, (236, 72, 153, 40)),  # Pink Dusk
            (0.78, 0.38, 300, (168, 85, 247, 38)),  # Violet
            (0.30, 0.76, 270, (251, 191, 36, 32)),  # Warm Gold
            (0.75, 0.74, 250, (244, 114, 182, 28))  # Rose
        ],
        "accent_badge": (249, 168, 212),
        "specular": (236, 72, 153)
    },
    {
        "name": "arctic_obsidian",
        "top": (10, 18, 28),
        "bot": (4, 7, 13),
        "orbs": [
            (0.20, 0.22, 290, (56, 189, 248, 40)),  # Sky Cyan
            (0.82, 0.36, 310, (99, 102, 241, 38)),  # Indigo
            (0.32, 0.78, 270, (250, 204, 21, 28)),  # Gold
            (0.74, 0.70, 250, (45, 212, 191, 30))   # Teal
        ],
        "accent_badge": (186, 230, 253),
        "specular": (56, 189, 248)
    }
]

CARD_STYLES = ["glassmorphism", "editorial", "cinema_gold"]

VIRAL_CTAS = [
    "Raat ke khayalon ke liye save karein  •  Apno ko tag karein",
    "Dil ko chhoo gaya toh like & save zaroor karein",
    "Apni story par share karein  •  Follow @stanger.man69",
    "Comment me 'SUKOON' likhein aur shayari DM me paayein",
    "Kisi khaas ke liye save karein  •  Dil se share karein",
    "Har lafz me ek ehsaas hai  •  Double tap zaroor karein"
]

def build_card_overlay(W: int, H: int, m_x: int, m_y: int, style_name: str, palette: Dict) -> Image.Image:
    """Builds a reusable luxury card overlay in one of 3 rotating visual styles."""
    card_overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card_overlay)
    spec = palette.get("specular", (168, 85, 247))

    # Ambient drop shadow
    cd.rounded_rectangle([m_x - 4, m_y - 4, W - m_x + 4, H - m_y + 4], radius=46, fill=(0, 0, 0, 95))

    if style_name == "editorial":
        # Viral Minimalist Charcoal Editorial Card
        cd.rounded_rectangle([m_x, m_y, W - m_x, H - m_y], radius=36, fill=(15, 17, 24, 222), outline=(255, 255, 255, 42), width=2)
        cd.line([m_x + 55, m_y + 125, W - m_x - 55, m_y + 125], fill=(255, 255, 255, 28), width=1)
    elif style_name == "cinema_gold":
        # Luxury Double-Bordered Gold Cinema Frame
        cd.rounded_rectangle([m_x, m_y, W - m_x, H - m_y], radius=32, fill=(10, 12, 20, 205), outline=(255, 218, 128, 95), width=2)
        cd.rounded_rectangle([m_x + 14, m_y + 14, W - m_x - 14, H - m_y - 14], radius=24, outline=(255, 218, 128, 36), width=1)
        cd.line([m_x + 60, m_y + 128, W - m_x - 60, m_y + 128], fill=(255, 218, 128, 55), width=1)
    else:
        # Signature Frosted Glassmorphism + Specular Highlight + Subtle Divider
        cd.rounded_rectangle([m_x, m_y, W - m_x, H - m_y], radius=44, fill=(14, 18, 34, 192), outline=(255, 255, 255, 36), width=2)
        cd.line([m_x + 55, m_y + 128, W - m_x - 55, m_y + 128], fill=(spec[0], spec[1], spec[2], 55), width=1)

    # Specular light reflection on top edge
    for lx in range(m_x + 50, W - m_x - 50):
        rel = (lx - (m_x + 50)) / (W - 2 * m_x - 100)
        alpha = int(215 * (math.sin(rel * 3.14159) ** 2))
        cd.point((lx, m_y + 1), fill=(255, 255, 255, alpha))
        cd.point((lx, m_y + 2), fill=(spec[0], spec[1], spec[2], int(alpha * 0.45)))

    return card_overlay


def get_font_by_type(font_type: str, size: int) -> ImageFont.FreeTypeFont:
    """Robust multi-platform font loader (Windows & Linux)."""
    candidates = {
        "serif_bold": [
            "C:/Windows/Fonts/georgiab.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
            "C:/Windows/Fonts/timesbd.ttf",
        ],
        "serif_reg": [
            "C:/Windows/Fonts/georgia.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
            "C:/Windows/Fonts/times.ttf",
        ],
        "sans_bold": [
            "C:/Windows/Fonts/segoeuib.ttf",
            "C:/Windows/Fonts/arialbd.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        ],
        "sans_reg": [
            "C:/Windows/Fonts/segoeui.ttf",
            "C:/Windows/Fonts/arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        ]
    }
    paths = candidates.get(font_type, candidates["sans_reg"])
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    try:
        return ImageFont.load_default(size=size)
    except Exception:
        return ImageFont.load_default()

def wrap_text(text: str, font: ImageFont.FreeTypeFont, max_width: int, draw: ImageDraw.ImageDraw) -> List[str]:
    lines = []
    paragraphs = text.split("\n")
    for para in paragraphs:
        if not para.strip():
            continue
        words = para.split(" ")
        current_line = []
        for word in words:
            test_line = " ".join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=font)
            w = bbox[2] - bbox[0]
            if w <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(" ".join(current_line))
                current_line = [word]
        if current_line:
            lines.append(" ".join(current_line))
    return lines

def layout_karaoke_words(text: str, font: ImageFont.FreeTypeFont, max_width: int, draw: ImageDraw.ImageDraw, total_height: int = 1920) -> Tuple[List[Dict], int]:
    """
    Computes precise (x, y) coordinates for each word to enable word-by-word glowing karaoke animation.
    """
    lines = []
    paragraphs = text.split("\n")
    for para in paragraphs:
        if not para.strip():
            continue
        words = para.split(" ")
        current_line = []
        for word in words:
            test_line = " ".join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=font)
            w = bbox[2] - bbox[0]
            if w <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(current_line)
                current_line = [word]
        if current_line:
            lines.append(current_line)

    line_h = 78
    start_y = (total_height - len(lines) * line_h) // 2 - 25
    karaoke_data = []
    counter = 0
    space_w = draw.textbbox((0, 0), " ", font=font)[2]

    for l_idx, w_list in enumerate(lines):
        line_w = draw.textbbox((0, 0), " ".join(w_list), font=font)[2]
        cx = (1080 - line_w) // 2
        cy = start_y + l_idx * line_h
        for w in w_list:
            wb = draw.textbbox((0, 0), w, font=font)
            ww = wb[2] - wb[0]
            karaoke_data.append({
                "word": w,
                "x": cx,
                "y": cy,
                "w": ww,
                "global_idx": counter,
                "is_last_line": (l_idx == len(lines) - 1 and len(lines) > 1)
            })
            cx += ww + space_w
            counter += 1

    return karaoke_data, start_y

def create_cinematic_background(width: int, height: int, palette: Optional[Dict] = None) -> Image.Image:
    """Creates a high-end luxury gradient background with ambient orbs and subtle 35mm film grain."""
    if not palette:
        palette = random.choice(PALETTES)

    c_top = palette["top"]
    c_bot = palette["bot"]
    base_arr = np.zeros((height, width, 3), dtype=np.uint8)
    for y in range(height):
        r = y / height
        base_arr[y, :] = (
            int(c_top[0]*(1-r) + c_bot[0]*r),
            int(c_top[1]*(1-r) + c_bot[1]*r),
            int(c_top[2]*(1-r) + c_bot[2]*r)
        )

    bokeh = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    b_draw = ImageDraw.Draw(bokeh)

    for rx, ry, r, c in palette["orbs"]:
        ox, oy = int(width * rx), int(height * ry)
        b_draw.ellipse([ox - r, oy - r, ox + r, oy + r], fill=c)

    bokeh = bokeh.filter(ImageFilter.GaussianBlur(95))
    base_img = Image.alpha_composite(Image.fromarray(base_arr).convert("RGBA"), bokeh)

    # Subtle film grain
    arr = np.array(base_img.convert("RGB"), dtype=np.int16)
    noise = np.random.normal(0, 5.5, (height, width, 1)).astype(np.int16)
    arr += noise
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    return Image.fromarray(arr).convert("RGBA")

def draw_verified_header(
    draw: ImageDraw.ImageDraw,
    card_x: int,
    card_y: int,
    card_w: int,
    category: str,
    handle: str,
    fonts: Dict[str, ImageFont.FreeTypeFont],
    palette: Dict
):
    """Draws a verified creator header with avatar monogram, verified badge, and category pill."""
    # Avatar
    av_x, av_y, av_r = card_x + 55, card_y + 55, 28
    # Gradient glow ring
    draw.ellipse([av_x - av_r - 2, av_y - av_r - 2, av_x + av_r + 2, av_y + av_r + 2], outline=(168, 85, 247, 220), width=2)
    draw.ellipse([av_x - av_r, av_y - av_r, av_x + av_r, av_y + av_r], fill=(26, 31, 52))
    # Monogram "SM"
    draw.text((av_x - 17, av_y - 15), "SM", fill=(255, 255, 255), font=fonts["sans_bold_med"])

    # Creator Display Name
    name_x, name_y = av_x + av_r + 18, av_y - 20
    draw.text((name_x, name_y), "Stranger", fill=(255, 255, 255), font=fonts["sans_bold_med"])
    nb = draw.textbbox((name_x, name_y), "Stranger", font=fonts["sans_bold_med"])

    # High-Definition Verified Blue Badge (✓)
    bx, by, br = nb[2] + 16, name_y + 16, 12
    draw.ellipse([bx - br, by - br, bx + br, by + br], fill=(56, 151, 240))
    draw.line([(bx - 5, by), (bx - 1, by + 4), (bx + 5, by - 4)], fill=(255, 255, 255), width=3)

    # Subtitle
    draw.text((name_x, name_y + 36), f"{handle}  •  432Hz Vibe", fill=(148, 163, 184), font=fonts["sans_small"])

    # Top Right Category Pill
    cat_text = f"✦  {category.upper()}"
    pb = draw.textbbox((0, 0), cat_text, font=fonts["sans_small"])
    pw = pb[2] - pb[0] + 28
    ph = pb[3] - pb[1] + 14
    px = card_x + card_w - pw - 45
    py = card_y + 45
    draw.rounded_rectangle([px, py, px + pw, py + ph], radius=14, fill=(255, 255, 255, 14), outline=(255, 255, 255, 32), width=1)
    draw.text((px + 14, py + 6), cat_text, fill=palette.get("accent_badge", (216, 180, 254)), font=fonts["sans_small"])


class MediaCreator:
    def __init__(self, handle: str = "@stanger.man69"):
        self.handle = handle

    def create_aesthetic_post(
        self,
        quote: str,
        category: str = "AESTHETIC POETRY",
        theme: Optional[str] = None
    ) -> Path:
        """
        Creates a high-resolution 1080x1350 (4:5 Portrait) modern, professional graphic card
        with rotating luxury visual styles and viral engagement CTAs.
        """
        W, H = 1080, 1350
        palette = random.choice(PALETTES)
        style_name = theme if theme in CARD_STYLES else random.choice(CARD_STYLES)
        base_bg = create_cinematic_background(W, H, palette)

        # Card geometry
        m_x, m_y = 60, 115
        card_w = W - 2 * m_x

        card_layer = build_card_overlay(W, H, m_x, m_y, style_name, palette)
        img = Image.alpha_composite(base_bg, card_layer)
        draw = ImageDraw.Draw(img)

        # Typography
        fonts = {
            "sans_bold_med": get_font_by_type("sans_bold", 32),
            "sans_small": get_font_by_type("sans_reg", 22),
            "serif_body": get_font_by_type("serif_bold", 46),
            "quote_mark": get_font_by_type("serif_bold", 130)
        }

        # 1. Verified Header
        draw_verified_header(draw, m_x, m_y, card_w, category, self.handle, fonts, palette)

        # 2. Large Stylized Opening Quote
        spec = palette.get("specular", (168, 85, 247))
        draw.text((m_x + 65, m_y + 145), "“", fill=(spec[0], spec[1], spec[2], 145), font=fonts["quote_mark"])

        # 3. Poetic Lines
        lines = wrap_text(quote, fonts["serif_body"], card_w - 180, draw)
        line_height = 78
        total_text_h = len(lines) * line_height
        start_y = (H - total_text_h) // 2 + 40

        for i, line in enumerate(lines):
            lb = draw.textbbox((0, 0), line, font=fonts["serif_body"])
            lw = lb[2] - lb[0]
            x = (W - lw) // 2
            y = start_y + (i * line_height)
            # Drop shadow
            draw.text((x + 2, y + 2), line, fill=(0, 0, 0, 205), font=fonts["serif_body"])
            # Highlight punchline in Champagne Gold
            is_last = (i == len(lines) - 1 and len(lines) > 1)
            text_color = (255, 218, 128) if is_last else (248, 250, 252)
            draw.text((x, y), line, fill=text_color, font=fonts["serif_body"])

        # 4. Palette-Matched Audio Waveform Spectrum (Bottom of card)
        num_bars = 26
        bar_w, bar_gap = 6, 8
        total_w = num_bars * (bar_w + bar_gap) - bar_gap
        start_bx = (W - total_w) // 2
        bar_base_y = H - m_y - 115

        for bi in range(num_bars):
            bh = int(12 + 30 * (math.sin(bi * 0.45) ** 2))
            bx1 = start_bx + bi * (bar_w + bar_gap)
            bx2 = bx1 + bar_w
            by1 = bar_base_y - bh
            by2 = bar_base_y
            col_r = int(spec[0] + (255 - spec[0]) * (bi / num_bars))
            col_g = int(spec[1] + (218 - spec[1]) * (bi / num_bars))
            col_b = int(spec[2] + (128 - spec[2]) * (bi / num_bars))
            draw.rounded_rectangle([bx1, by1, bx2, by2], radius=3, fill=(col_r, col_g, col_b, 210))

        # 5. Rotating Viral Engagement Footer CTA
        footer_txt = random.choice(VIRAL_CTAS)
        fb = draw.textbbox((0, 0), footer_txt, font=fonts["sans_small"])
        fw = fb[2] - fb[0]
        draw.text(((W - fw) // 2, H - m_y - 68), footer_txt, fill=(148, 163, 184), font=fonts["sans_small"])

        timestamp = int(time.time())
        filename = POSTS_DIR / f"post_{timestamp}.jpg"
        img.convert("RGB").save(filename, "JPEG", quality=95)
        return filename

    def create_aesthetic_carousel(
        self,
        hook: str,
        quote: str,
        category: str = "AESTHETIC POETRY",
        theme: Optional[str] = None
    ) -> List[Path]:
        """
        Creates a 3-slide 1080x1350 (4:5 Portrait) Swipeable Carousel Post:
        - Slide 1: Curiosity Hook Cover + 'SWIPE >>>' indicator
        - Slide 2: Full Shayari with Champagne Gold Punchline
        - Slide 3: Save / Share / Follow CTA Outro
        """
        W, H = 1080, 1350
        palette = random.choice(PALETTES)
        style_name = theme if theme in CARD_STYLES else random.choice(CARD_STYLES)
        spec = palette.get("specular", (168, 85, 247))
        m_x, m_y = 60, 115
        card_w = W - 2 * m_x

        base_bg = create_cinematic_background(W, H, palette)
        card_layer = build_card_overlay(W, H, m_x, m_y, style_name, palette)
        fonts = {
            "sans_bold_med": get_font_by_type("sans_bold", 32),
            "sans_small": get_font_by_type("sans_reg", 22),
            "serif_hook": get_font_by_type("serif_bold", 54),
            "serif_body": get_font_by_type("serif_bold", 46),
            "quote_mark": get_font_by_type("serif_bold", 130)
        }

        timestamp = int(time.time())
        slide_paths: List[Path] = []

        # --- SLIDE 1: HOOK COVER ---
        s1 = Image.alpha_composite(base_bg.copy(), card_layer)
        d1 = ImageDraw.Draw(s1)
        draw_verified_header(d1, m_x, m_y, card_w, category, self.handle, fonts, palette)
        d1.text((m_x + 65, m_y + 150), "“", fill=(spec[0], spec[1], spec[2], 145), font=fonts["quote_mark"])

        hook_txt = (hook or "Ye baat hamesha yaad rakhna...").strip()
        h_lines = wrap_text(hook_txt, fonts["serif_hook"], card_w - 180, d1)
        lh_h = 84
        sy_h = (H - len(h_lines) * lh_h) // 2 + 20
        for i, hl in enumerate(h_lines):
            hb = d1.textbbox((0, 0), hl, font=fonts["serif_hook"])
            hx = (W - (hb[2] - hb[0])) // 2
            hy = sy_h + i * lh_h
            d1.text((hx + 2, hy + 2), hl, fill=(0, 0, 0, 205), font=fonts["serif_hook"])
            d1.text((hx, hy), hl, fill=(255, 248, 230), font=fonts["serif_hook"])

        # Swipe pill
        swipe_txt = "AAGE PADHNE KE LIYE SWIPE KAREIN   >>>"
        sb = d1.textbbox((0, 0), swipe_txt, font=fonts["sans_small"])
        sw = sb[2] - sb[0] + 44
        sh = sb[3] - sb[1] + 20
        sx = (W - sw) // 2
        sy_pill = H - m_y - 105
        d1.rounded_rectangle([sx, sy_pill, sx + sw, sy_pill + sh], radius=22, fill=(spec[0], spec[1], spec[2], 55), outline=(255, 218, 128, 180), width=2)
        d1.text((sx + 22, sy_pill + 8), swipe_txt, fill=(255, 218, 128), font=fonts["sans_small"])
        d1.text(((W - 40) // 2, H - m_y - 52), "1 / 3", fill=(148, 163, 184), font=fonts["sans_small"])

        p1 = POSTS_DIR / f"carousel_{timestamp}_1.jpg"
        s1.convert("RGB").save(p1, "JPEG", quality=95)
        slide_paths.append(p1)

        # --- SLIDE 2: MAIN SHAYARI ---
        s2 = Image.alpha_composite(base_bg.copy(), card_layer)
        d2 = ImageDraw.Draw(s2)
        draw_verified_header(d2, m_x, m_y, card_w, category, self.handle, fonts, palette)
        d2.text((m_x + 65, m_y + 145), "“", fill=(spec[0], spec[1], spec[2], 145), font=fonts["quote_mark"])

        q_lines = wrap_text(quote, fonts["serif_body"], card_w - 180, d2)
        lh_q = 78
        sy_q = (H - len(q_lines) * lh_q) // 2 + 30
        for i, ql in enumerate(q_lines):
            qb = d2.textbbox((0, 0), ql, font=fonts["serif_body"])
            qx = (W - (qb[2] - qb[0])) // 2
            qy = sy_q + i * lh_q
            d2.text((qx + 2, qy + 2), ql, fill=(0, 0, 0, 205), font=fonts["serif_body"])
            is_last = (i == len(q_lines) - 1 and len(q_lines) > 1)
            d2.text((qx, qy), ql, fill=(255, 218, 128) if is_last else (248, 250, 252), font=fonts["serif_body"])

        num_bars = 26
        bar_w, bar_gap = 6, 8
        start_bx = (W - (num_bars * (bar_w + bar_gap) - bar_gap)) // 2
        bar_base_y = H - m_y - 105
        for bi in range(num_bars):
            bh = int(12 + 28 * (math.sin(bi * 0.45) ** 2))
            bx1 = start_bx + bi * (bar_w + bar_gap)
            col_r = int(spec[0] + (255 - spec[0]) * (bi / num_bars))
            col_g = int(spec[1] + (218 - spec[1]) * (bi / num_bars))
            col_b = int(spec[2] + (128 - spec[2]) * (bi / num_bars))
            d2.rounded_rectangle([bx1, bar_base_y - bh, bx1 + bar_w, bar_base_y], radius=3, fill=(col_r, col_g, col_b, 210))
        d2.text(((W - 40) // 2, H - m_y - 52), "2 / 3", fill=(148, 163, 184), font=fonts["sans_small"])

        p2 = POSTS_DIR / f"carousel_{timestamp}_2.jpg"
        s2.convert("RGB").save(p2, "JPEG", quality=95)
        slide_paths.append(p2)

        # --- SLIDE 3: SAVE & FOLLOW OUTRO ---
        s3 = Image.alpha_composite(base_bg.copy(), card_layer)
        d3 = ImageDraw.Draw(s3)
        draw_verified_header(d3, m_x, m_y, card_w, category, self.handle, fonts, palette)

        outro_lines = [
            ("Dil ko chhoo gaya?", (255, 218, 128), fonts["serif_hook"]),
            ("Raat ke khayalon ke liye save karein", (248, 250, 252), fonts["serif_body"]),
            (f"Roz nayi shayari ke liye follow karein {self.handle}", (180, 195, 215), fonts["sans_bold_med"])
        ]
        oy = (H - 280) // 2
        for txt, col, fnt in outro_lines:
            ob = d3.textbbox((0, 0), txt, font=fnt)
            ox = (W - (ob[2] - ob[0])) // 2
            d3.text((ox + 2, oy + 2), txt, fill=(0, 0, 0, 190), font=fnt)
            d3.text((ox, oy), txt, fill=col, font=fnt)
            oy += 100

        d3.text(((W - 40) // 2, H - m_y - 52), "3 / 3", fill=(148, 163, 184), font=fonts["sans_small"])

        p3 = POSTS_DIR / f"carousel_{timestamp}_3.jpg"
        s3.convert("RGB").save(p3, "JPEG", quality=95)
        slide_paths.append(p3)

        return slide_paths

    def create_aesthetic_reel(
        self,
        hook: str,
        quote: str,
        category: str = "AESTHETIC REELS",
        duration_sec: int = 12,
        fps: int = 30,
        hook_end_sec: Optional[float] = None,
        speech_end_sec: Optional[float] = None,
        audio_envelope: Optional[List[float]] = None
    ) -> Path:
        """
        Creates a vertical 1080x1920 (9:16) MP4 video reel with:
        - 6 Luxury Color Palettes + 3 Rotating Card Designs
        - Floating Golden Stardust Particles & Cinematic Rain/Bokeh
        - Voice-Synced Word-by-Word Glowing Champagne Gold Karaoke Animation
        - Real-Time Voice-Reactive Audio Spectrum Equalizer
        - High-CTR Fully-Lit Cover Thumbnail
        """
        W, H = 1080, 1920
        total_frames = duration_sec * fps
        timestamp = int(time.time())
        output_file = REELS_DIR / f"reel_{timestamp}.mp4"

        fonts = {
            "sans_bold_med": get_font_by_type("sans_bold", 34),
            "sans_small": get_font_by_type("sans_reg", 24),
            "hook": get_font_by_type("serif_bold", 52),
            "quote": get_font_by_type("serif_bold", 46),
            "quote_mark": get_font_by_type("serif_bold", 130)
        }

        # Card geometry
        m_x, m_y = 65, 200
        card_w = W - 2 * m_x

        dummy_img = Image.new("RGB", (W, H))
        d_draw = ImageDraw.Draw(dummy_img)
        hook_lines = wrap_text(hook, fonts["hook"], card_w - 180, d_draw)
        karaoke_words, quote_start_y = layout_karaoke_words(quote, fonts["quote"], card_w - 180, d_draw, total_height=H)
        total_words = max(1, len(karaoke_words))

        # Check for custom B-roll video clip in assets/backgrounds/
        broll_clips = list(BACKGROUNDS_DIR.glob("*.mp4")) + list(BACKGROUNDS_DIR.glob("*.mov"))
        broll_cap = None
        if broll_clips:
            chosen_clip = random.choice(broll_clips)
            broll_cap = cv2.VideoCapture(str(chosen_clip))
            print(f"[B-Roll] Using video background from assets/backgrounds/: {chosen_clip.name}")
        else:
            print("[B-Roll] Using procedural cinematic night bokeh & golden stardust simulation")

        # Procedural Rain & Floating Golden Stardust Particles
        num_drops = 55
        raindrops = [
            {
                "x": random.randint(30, W - 30),
                "y": random.randint(0, H),
                "r": random.uniform(2.0, 4.0),
                "speed": random.uniform(0.8, 2.4),
                "streak": random.uniform(6.0, 14.0)
            }
            for _ in range(num_drops)
        ]
        stardust = [
            {
                "x": random.uniform(40, W - 40),
                "y": random.uniform(40, H - 40),
                "r": random.uniform(1.8, 4.2),
                "vy": random.uniform(-1.1, -0.35),
                "vx": random.uniform(-0.25, 0.25),
                "phase": random.uniform(0, 6.28)
            }
            for _ in range(36)
        ]

        # Night city traffic bokeh orbs + rotating style
        palette = random.choice(PALETTES)
        style_name = random.choice(CARD_STYLES)
        spec = palette.get("specular", (168, 85, 247))
        base_ambient_bg = create_cinematic_background(W, H, palette)

        # Pre-render Card + Verified Header + CTA Footer ONCE outside loop (saves 200MB+ RAM & CPU)
        card_overlay = build_card_overlay(W, H, m_x, m_y, style_name, palette)
        card_draw = ImageDraw.Draw(card_overlay)
        draw_verified_header(card_draw, m_x, m_y, card_w, category, self.handle, fonts, palette)
        footer_cta = random.choice(VIRAL_CTAS)
        fb = card_draw.textbbox((0, 0), footer_cta, font=fonts["sans_small"])
        card_draw.text(((W - (fb[2] - fb[0])) // 2, H - m_y - 68), footer_cta, fill=(148, 163, 184, 210), font=fonts["sans_small"])

        # Video Writer
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        writer = cv2.VideoWriter(str(output_file), fourcc, fps, (W, H))

        # Exact Voice-Synced Hook & Karaoke Timing
        h_sec = hook_end_sec if (hook_end_sec and 1.2 <= hook_end_sec < duration_sec - 2.5) else 2.8
        hook_end_frame = int(h_sec * fps)
        karaoke_start_frame = hook_end_frame
        s_end = speech_end_sec if (speech_end_sec and speech_end_sec > h_sec + 1.0) else (duration_sec - 2.0)
        karaoke_end_frame = min(total_frames - int(0.8 * fps), max(karaoke_start_frame + int(fps * 1.5), int(s_end * fps)))
        frames_per_word = max(1, (karaoke_end_frame - karaoke_start_frame) // total_words)

        for frame_idx in range(total_frames):
            # 1. Base B-Roll Layer
            if broll_cap and broll_cap.isOpened():
                ret, b_frame = broll_cap.read()
                if not ret:
                    broll_cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    ret, b_frame = broll_cap.read()
                if ret:
                    b_frame_resized = cv2.resize(b_frame, (W, H))
                    b_frame_dark = cv2.convertScaleAbs(b_frame_resized, alpha=0.45, beta=-15)
                    frame_img = Image.fromarray(cv2.cvtColor(b_frame_dark, cv2.COLOR_BGR2RGB)).convert("RGBA")
                else:
                    frame_img = base_ambient_bg.copy()
            else:
                frame_img = base_ambient_bg.copy()
                bg_draw = ImageDraw.Draw(frame_img)
                for r in raindrops:
                    r["y"] = (r["y"] + r["speed"]) % H
                    rx, ry, rr, sl = int(r["x"]), int(r["y"]), r["r"], r["streak"]
                    bg_draw.line([rx, ry - sl, rx, ry], fill=(210, 225, 255, 55), width=int(rr * 0.75))
                    bg_draw.ellipse([rx - rr, ry - rr, rx + rr, ry + rr], fill=(235, 245, 255, 110))
                for sd in stardust:
                    sd["y"] = (sd["y"] + sd["vy"]) % H
                    sd["x"] = (sd["x"] + sd["vx"]) % W
                    pulse = 0.5 + 0.5 * math.sin(frame_idx * 0.08 + sd["phase"])
                    a_sd = int(75 + 120 * pulse)
                    sx, sy, sr = int(sd["x"]), int(sd["y"]), sd["r"]
                    bg_draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 220, 140, a_sd))

            # 2. Composite Pre-Rendered Card + Verified Header + Footer
            frame_img = Image.alpha_composite(frame_img, card_overlay)
            draw = ImageDraw.Draw(frame_img)

            # 3. Real-Time Voice-Reactive Audio Spectrum Equalizer
            num_bars = 28
            bar_w, bar_gap = 6, 8
            tot_w = num_bars * (bar_w + bar_gap) - bar_gap
            start_bx = (W - tot_w) // 2
            base_by = H - m_y - 105
            voice_amp = audio_envelope[frame_idx] if (audio_envelope and frame_idx < len(audio_envelope)) else None

            for bi in range(num_bars):
                if voice_amp is not None:
                    center_falloff = 1.0 - 0.55 * abs((bi - num_bars / 2.0) / (num_bars / 2.0))
                    ripple = 0.65 + 0.35 * (math.sin(frame_idx * 0.35 + bi * 0.6) ** 2)
                    h_wave = int(8 + 46 * voice_amp * center_falloff * ripple)
                else:
                    h_wave = int(10 + 26 * (math.sin(frame_idx * 0.22 + bi * 0.45) ** 2) + 14 * (math.cos(frame_idx * 0.15 - bi * 0.3) ** 2))
                bx1 = start_bx + bi * (bar_w + bar_gap)
                bx2 = bx1 + bar_w
                by1 = base_by - h_wave
                by2 = base_by
                col_r = int(spec[0] + (255 - spec[0]) * (bi / num_bars))
                col_g = int(spec[1] + (218 - spec[1]) * (bi / num_bars))
                col_b = int(spec[2] + (128 - spec[2]) * (bi / num_bars))
                draw.rounded_rectangle([bx1, by1, bx2, by2], radius=3, fill=(col_r, col_g, col_b, 220))

            # Phase 1: Hook Line
            if frame_idx < hook_end_frame:
                t = min(1.0, frame_idx / (0.7 * fps))
                ease = t * t * (3 - 2 * t)
                alpha = int(ease * 255)
                offset_y = int((1.0 - ease) * 20)

                total_h = len(hook_lines) * 82
                sy = (H - total_h) // 2 + offset_y
                for i, hl in enumerate(hook_lines):
                    hb = draw.textbbox((0, 0), hl, font=fonts["hook"])
                    hw = hb[2] - hb[0]
                    x = (W - hw) // 2
                    y = sy + (i * 82)
                    draw.text((x + 2, y + 2), hl, fill=(0, 0, 0, alpha), font=fonts["hook"])
                    draw.text((x, y), hl, fill=(255, 255, 255, alpha), font=fonts["hook"])
            else:
                # Phase 2: Word-by-Word Glowing Karaoke Animation
                draw.text((m_x + 65, quote_start_y - 90), "“", fill=(spec[0], spec[1], spec[2], 145), font=fonts["quote_mark"])
                active_word_idx = (frame_idx - karaoke_start_frame) // frames_per_word

                for w_item in karaoke_words:
                    w_text = w_item["word"]
                    wx, wy = w_item["x"], w_item["y"]
                    g_idx = w_item["global_idx"]
                    is_last = w_item["is_last_line"]

                    draw.text((wx + 2, wy + 2), w_text, fill=(0, 0, 0, 200), font=fonts["quote"])

                    if g_idx < active_word_idx:
                        col = (255, 218, 128) if is_last else (248, 250, 252)
                        draw.text((wx, wy), w_text, fill=col, font=fonts["quote"])
                    elif g_idx == active_word_idx:
                        glow_col = (255, 242, 170)
                        draw.text((wx - 1, wy), w_text, fill=(245, 158, 11, 140), font=fonts["quote"])
                        draw.text((wx + 1, wy), w_text, fill=(245, 158, 11, 140), font=fonts["quote"])
                        draw.text((wx, wy), w_text, fill=glow_col, font=fonts["quote"])
                    else:
                        draw.text((wx, wy), w_text, fill=(140, 150, 175, 115), font=fonts["quote"])

            # 4. Glowing Bottom Progress Bar
            progress_ratio = frame_idx / total_frames
            bar_w_prog = int((W - 2 * m_x) * progress_ratio)
            draw.line([m_x, H - m_y - 12, m_x + bar_w_prog, H - m_y - 12], fill=(spec[0], spec[1], spec[2]), width=4)

            cv_frame = cv2.cvtColor(np.array(frame_img.convert("RGB")), cv2.COLOR_RGB2BGR)
            writer.write(cv_frame)

        writer.release()
        if broll_cap:
            broll_cap.release()

        # Generate High-CTR Fully-Lit Reel Cover Thumbnail (shows full crisp quote instead of dim karaoke frame)
        thumb_path = output_file.with_suffix(".jpg")
        cover_img = Image.alpha_composite(base_ambient_bg.copy(), card_overlay)
        c_draw = ImageDraw.Draw(cover_img)
        c_draw.text((m_x + 65, quote_start_y - 90), "“", fill=(spec[0], spec[1], spec[2], 145), font=fonts["quote_mark"])
        for w_item in karaoke_words:
            wx, wy = w_item["x"], w_item["y"]
            c_draw.text((wx + 2, wy + 2), w_item["word"], fill=(0, 0, 0, 200), font=fonts["quote"])
            col = (255, 218, 128) if w_item["is_last_line"] else (248, 250, 252)
            c_draw.text((wx, wy), w_item["word"], fill=col, font=fonts["quote"])
        cover_img.convert("RGB").save(str(thumb_path), "JPEG", quality=92)

        import gc
        gc.collect()

        return output_file
