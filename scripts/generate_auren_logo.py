import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def create_auren_logo(scale=2):
    w, h = 400 * scale, 126 * scale
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Emblem Center & Dimensions
    emblem_cx = 64 * scale
    emblem_cy = 63 * scale
    radius = 36 * scale

    # Colors
    c_blue_primary = (0, 82, 217, 255)       # #0052D9
    c_blue_electric = (38, 111, 232, 255)    # #266fe8
    c_blue_glow = (96, 165, 250, 255)        # #60a5fa
    c_blue_light = (147, 197, 253, 255)      # #93c5fd
    c_white = (255, 255, 255, 255)

    # 1. Draw glowing background aura for emblem
    glow_img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow_img)
    glow_draw.ellipse(
        [emblem_cx - radius*1.4, emblem_cy - radius*1.4, emblem_cx + radius*1.4, emblem_cy + radius*1.4],
        fill=(0, 82, 217, 60)
    )
    glow_img = glow_img.filter(ImageFilter.GaussianBlur(15 * scale))
    img.alpha_composite(glow_img)

    # 2. Draw Hexagonal Neural Shield
    import math
    hex_points = []
    for i in range(6):
        angle_deg = 60 * i - 30
        angle_rad = math.radians(angle_deg)
        x = emblem_cx + radius * math.cos(angle_rad)
        y = emblem_cy + radius * math.sin(angle_rad)
        hex_points.append((x, y))

    draw.polygon(hex_points, fill=(10, 30, 65, 220), outline=c_blue_electric, width=int(2.5 * scale))

    # 3. Draw Stylized Futuristic "A" inside emblem
    # Left leg, right leg, peak, crossbar
    top_p = (emblem_cx, emblem_cy - radius * 0.65)
    left_p = (emblem_cx - radius * 0.55, emblem_cy + radius * 0.55)
    right_p = (emblem_cx + radius * 0.55, emblem_cy + radius * 0.55)
    bar_l = (emblem_cx - radius * 0.32, emblem_cy + radius * 0.12)
    bar_r = (emblem_cx + radius * 0.32, emblem_cy + radius * 0.12)

    # Draw lines of the "A"
    draw.line([left_p, top_p, right_p], fill=c_white, width=int(4 * scale))
    draw.line([bar_l, bar_r], fill=c_blue_electric, width=int(3.5 * scale))

    # Neural node points at vertices
    for pt in [top_p, left_p, right_p, bar_l, bar_r]:
        r_node = 3.5 * scale
        draw.ellipse([pt[0] - r_node, pt[1] - r_node, pt[0] + r_node, pt[1] + r_node], fill=c_blue_light, outline=c_white, width=int(1*scale))

    # Apex glowing pulse
    draw.ellipse([top_p[0] - 5*scale, top_p[1] - 5*scale, top_p[0] + 5*scale, top_p[1] + 5*scale], fill=(255, 255, 255, 230))

    # 4. Typography: "AUREN"
    font_path_bold = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
    if not os.path.exists(font_path_bold):
        font_path_bold = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

    font_title = ImageFont.truetype(font_path_bold, int(46 * scale))
    font_sub = ImageFont.truetype(font_path_bold, int(11 * scale))

    text_x = emblem_cx + radius + int(24 * scale)
    title_y = emblem_cy - int(32 * scale)

    # Draw "AUREN" title in clean white
    draw.text((text_x, title_y), "AUREN", font=font_title, fill=c_white)

    # Draw Subtitle "ENTERPRISE INTELLIGENCE"
    sub_y = title_y + int(48 * scale)
    draw.text((text_x + int(2 * scale), sub_y), "ENTERPRISE INTELLIGENCE", font=font_sub, fill=c_blue_glow)

    # Downsample using Lanczos
    final_img = img.resize((400, 126), Image.Resampling.LANCZOS)
    return final_img

def create_auren_icon(size=64):
    scale = 4
    w, h = size * scale, size * scale
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = w / 2, h / 2
    radius = (w / 2) * 0.85

    c_blue_primary = (0, 82, 217, 255)
    c_blue_electric = (38, 111, 232, 255)
    c_blue_light = (147, 197, 253, 255)
    c_white = (255, 255, 255, 255)

    import math
    hex_points = []
    for i in range(6):
        angle_deg = 60 * i - 30
        angle_rad = math.radians(angle_deg)
        x = cx + radius * math.cos(angle_rad)
        y = cy + radius * math.sin(angle_rad)
        hex_points.append((x, y))

    draw.polygon(hex_points, fill=(6, 24, 58, 255), outline=c_blue_electric, width=int(5 * scale))

    top_p = (cx, cy - radius * 0.65)
    left_p = (cx - radius * 0.55, cy + radius * 0.55)
    right_p = (cx + radius * 0.55, cy + radius * 0.55)
    bar_l = (cx - radius * 0.32, cy + radius * 0.12)
    bar_r = (cx + radius * 0.32, cy + radius * 0.12)

    draw.line([left_p, top_p, right_p], fill=c_white, width=int(6 * scale))
    draw.line([bar_l, bar_r], fill=c_blue_electric, width=int(5 * scale))

    for pt in [top_p, left_p, right_p, bar_l, bar_r]:
        r_node = 5 * scale
        draw.ellipse([pt[0] - r_node, pt[1] - r_node, pt[0] + r_node, pt[1] + r_node], fill=c_blue_light, outline=c_white, width=int(2*scale))

    draw.ellipse([top_p[0] - 7*scale, top_p[1] - 7*scale, top_p[0] + 7*scale, top_p[1] + 7*scale], fill=(255, 255, 255, 240))

    final_img = img.resize((size, size), Image.Resampling.LANCZOS)
    return final_img

if __name__ == "__main__":
    logo = create_auren_logo()
    out_dir = "/tmp/auren_assets"
    os.makedirs(out_dir, exist_ok=True)
    logo.save(os.path.join(out_dir, "auren.png"), "PNG")
    print("Generated AUREN logo 400x126")

    icon = create_auren_icon(64)
    icon.save(os.path.join(out_dir, "favicon.png"), "PNG")
    icon.save(os.path.join(out_dir, "favicon.ico"), format="ICO", sizes=[(64, 64), (32, 32), (16, 16)])
    print("Generated AUREN favicon.ico and favicon.png")
