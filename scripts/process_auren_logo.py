import os
from PIL import Image, ImageChops

SRC_PATH = "/mnt/c/Users/HomePC/.gemini/antigravity/brain/b4da1f77-e3bf-48f9-a452-cba221753235/.user_uploaded/media_1796046107271_217d889d.png"
OUT_DIR = "/tmp/auren_processed"
os.makedirs(OUT_DIR, exist_ok=True)

im = Image.open(SRC_PATH).convert("RGBA")
gray = im.convert("L")

# Crop to tight bounding box of letters with small padding
bbox = gray.point(lambda p: 255 if p > 30 else 0).getbbox()
pad = 12
w, h = im.size
crop_box = (
    max(0, bbox[0] - pad),
    max(0, bbox[1] - pad),
    min(w, bbox[2] + pad),
    min(h, bbox[3] + pad)
)
cropped = im.crop(crop_box)
crop_gray = cropped.convert("L")

# Create White on Transparent (RGBA)
cw, ch = cropped.size
white_logo = Image.new("RGBA", (cw, ch), (255, 255, 255, 0))
for x in range(cw):
    for y in range(ch):
        lum = crop_gray.getpixel((x, y))
        if lum > 15:
            # Smooth alpha curve
            alpha = min(255, int(lum * 1.15))
            white_logo.putpixel((x, y), (255, 255, 255, alpha))

white_logo.save(os.path.join(OUT_DIR, "auren_logo_white.png"), "PNG")
print("Saved auren_logo_white.png:", white_logo.size)

# Create Electric Blue (#0052D9) on Transparent
blue_logo = Image.new("RGBA", (cw, ch), (0, 82, 217, 0))
for x in range(cw):
    for y in range(ch):
        lum = crop_gray.getpixel((x, y))
        if lum > 15:
            alpha = min(255, int(lum * 1.15))
            blue_logo.putpixel((x, y), (0, 82, 217, alpha))

blue_logo.save(os.path.join(OUT_DIR, "auren_logo_blue.png"), "PNG")
print("Saved auren_logo_blue.png:", blue_logo.size)

# Create 400x126 standardized versions for header & navigation
# Standard aspect ratio fit
def make_standard(logo_img, target_w=400, target_h=126, bg_dark=False):
    canvas = Image.new("RGBA", (target_w, target_h), (5, 7, 11, 255) if bg_dark else (0, 0, 0, 0))
    # Scale logo to fit nicely with generous breathing room
    scale = min((target_w * 0.85) / cw, (target_h * 0.55) / ch)
    nw, nh = int(cw * scale), int(ch * scale)
    scaled = logo_img.resize((nw, nh), Image.Resampling.LANCZOS)
    offset_x = (target_w - nw) // 2
    offset_y = (target_h - nh) // 2
    canvas.alpha_composite(scaled, (offset_x, offset_y))
    return canvas

std_white = make_standard(white_logo, 400, 126)
std_white.save(os.path.join(OUT_DIR, "auren_std_white.png"), "PNG")

std_dark_bg = make_standard(white_logo, 400, 126, bg_dark=True)
std_dark_bg.save(os.path.join(OUT_DIR, "auren_std_dark.png"), "PNG")

# Extract the "A" mark (first letter) for the favicon
# The "A" is roughly the first 1/5th of the crop
a_box = (0, 0, int(cw * 0.22), ch)
a_crop = white_logo.crop(a_box)
# find non-transparent bbox
a_alpha = a_crop.split()[-1]
a_bbox = a_alpha.getbbox()
a_tight = a_crop.crop(a_bbox)
# Fit inside 64x64 favicon canvas
fav = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
ascale = min(44 / a_tight.size[0], 44 / a_tight.size[1])
anw, anh = int(a_tight.size[0] * ascale), int(a_tight.size[1] * ascale)
a_scaled = a_tight.resize((anw, anh), Image.Resampling.LANCZOS)
fav.alpha_composite(a_scaled, ((64 - anw) // 2, (64 - anh) // 2))

fav.save(os.path.join(OUT_DIR, "favicon.png"), "PNG")
fav.save(os.path.join(OUT_DIR, "favicon.ico"), format="ICO", sizes=[(64, 64), (32, 32), (16, 16)])
print("Saved favicon.ico and favicon.png")
