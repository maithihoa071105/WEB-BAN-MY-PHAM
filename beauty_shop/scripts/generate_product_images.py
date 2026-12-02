"""
Tạo ảnh minh họa (400x400) cho các sản phẩm mỹ phẩm mẫu trong sample_data.py
và lưu vào static/images/products/<slug>.jpg.

Đây chỉ là ảnh tạm (chai/lọ/tuýp vẽ đơn giản kèm tên sản phẩm) để giao diện có ảnh ngay.
Khi có ảnh thật: chép đè lên file cùng tên, hoặc upload ảnh ở trang quản trị / dùng link_image.py.

Chạy từ thư mục dự án:   python scripts/generate_product_images.py
Cần Pillow:               pip install pillow
"""
import colorsys
import hashlib
import os
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from sample_data import SAMPLE_PRODUCTS, PARENT_OF, image_name  # noqa: E402

OUT_DIR = os.path.join(ROOT, "static", "images", "products")
SIZE = 400

# Màu nền (trên, dưới) theo danh mục chính
BG = {
    "Chăm sóc da mặt": ((232, 247, 244), (200, 232, 226)),
    "Trang điểm": ((255, 236, 242), (250, 205, 222)),
    "Chăm sóc cơ thể": ((232, 242, 252), (200, 222, 246)),
    "Chăm sóc tóc": ((255, 244, 226), (250, 224, 186)),
    "Nước hoa": ((240, 234, 252), (216, 204, 244)),
    "Dụng cụ làm đẹp": ((238, 246, 234), (210, 230, 200)),
}


def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", "arialbd.ttf" if bold else "arial.ttf"]
    for n in names:
        for base in ("", "/usr/share/fonts/truetype/dejavu/", "C:/Windows/Fonts/", "/Library/Fonts/", "/System/Library/Fonts/Supplemental/"):
            try:
                return ImageFont.truetype(base + n, size)
            except OSError:
                continue
    return ImageFont.load_default()


# Khoảng sắc độ (hue, 0-1) theo danh mục để màu sản phẩm hợp ngành hàng
HUE = {
    "Chăm sóc da mặt": (0.46, 0.60),    # xanh ngọc -> xanh dương nhạt
    "Trang điểm": (0.94, 1.03),         # hồng -> đỏ -> san hô
    "Chăm sóc cơ thể": (0.52, 0.66),    # xanh da trời
    "Chăm sóc tóc": (0.07, 0.16),       # hổ phách -> vàng
    "Nước hoa": (0.72, 0.90),           # tím -> hồng tím
    "Dụng cụ làm đẹp": (0.25, 0.40),    # xanh lá
}


def accent(name, category=None):
    """Màu nhấn ổn định theo tên sản phẩm (trong dải màu của danh mục)."""
    h = int(hashlib.md5(name.encode("utf-8")).hexdigest()[:4], 16) / 65535
    lo, hi = HUE.get(category, (0.0, 1.0))
    h = (lo + h * (hi - lo)) % 1.0
    r, g, b = colorsys.hsv_to_rgb(h, 0.5, 0.88)
    return int(r * 255), int(g * 255), int(b * 255)


def darker(c, f=0.78):
    return tuple(int(v * f) for v in c)


def gradient(top, bottom):
    img = Image.new("RGB", (SIZE, SIZE), top)
    px = ImageDraw.Draw(img)
    for y in range(SIZE):
        t = y / (SIZE - 1)
        px.line([(0, y), (SIZE, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img


def shadow(d, cx, base_y, w):
    d.ellipse([cx - w, base_y - 8, cx + w, base_y + 12], fill=(0, 0, 0, 0))
    d.ellipse([cx - w, base_y - 6, cx + w, base_y + 10], fill=(190, 170, 180))


def draw_pump_bottle(d, col):
    cx, top, bottom = 200, 70, 270
    shadow(d, cx, bottom, 70)
    d.rounded_rectangle([cx - 58, top + 70, cx + 58, bottom], radius=20, fill=col)
    d.rounded_rectangle([cx - 58, top + 70, cx + 58, top + 100], radius=14, fill=darker(col, 0.9))
    d.rectangle([cx - 14, top + 40, cx + 14, top + 72], fill=(235, 235, 240))
    d.rounded_rectangle([cx - 30, top + 22, cx + 22, top + 42], radius=6, fill=(250, 250, 252))
    d.rectangle([cx + 14, top + 26, cx + 40, top + 34], fill=(250, 250, 252))
    d.rounded_rectangle([cx - 36, top + 130, cx + 36, top + 190], radius=10, fill=(255, 255, 255))
    d.rounded_rectangle([cx - 28, top + 142, cx + 28, top + 150], radius=3, fill=darker(col, 0.9))
    d.rounded_rectangle([cx - 20, top + 160, cx + 20, top + 166], radius=3, fill=(220, 220, 228))


def draw_tube(d, col):
    cx, top, bottom = 200, 60, 275
    shadow(d, cx, bottom, 60)
    d.polygon([(cx - 52, top + 40), (cx + 52, top + 40), (cx + 46, bottom), (cx - 46, bottom)], fill=col)
    d.rectangle([cx - 52, top + 30, cx + 52, top + 48], fill=darker(col, 0.88))
    d.rectangle([cx - 46, bottom - 2, cx + 46, bottom + 6], fill=(240, 240, 245))
    d.rounded_rectangle([cx - 44, top - 4, cx + 44, top + 30], radius=8, fill=(250, 250, 252))
    d.rounded_rectangle([cx - 34, top + 90, cx + 34, top + 160], radius=8, fill=(255, 255, 255))
    d.rounded_rectangle([cx - 24, top + 105, cx + 24, top + 113], radius=3, fill=darker(col, 0.9))
    d.rounded_rectangle([cx - 16, top + 125, cx + 16, top + 130], radius=3, fill=(220, 220, 228))


def draw_jar(d, col):
    cx, bottom = 200, 270
    shadow(d, cx, bottom, 95)
    d.rounded_rectangle([cx - 85, 150, cx + 85, bottom], radius=22, fill=col)
    d.rounded_rectangle([cx - 90, 108, cx + 90, 160], radius=14, fill=(250, 250, 252))
    d.rectangle([cx - 90, 148, cx + 90, 160], fill=(225, 225, 232))
    d.rounded_rectangle([cx - 50, 185, cx + 50, 245], radius=10, fill=(255, 255, 255))
    d.rounded_rectangle([cx - 36, 200, cx + 36, 208], radius=3, fill=darker(col, 0.9))
    d.rounded_rectangle([cx - 24, 222, cx + 24, 227], radius=3, fill=(220, 220, 228))


def draw_lipstick(d, col):
    cx, bottom = 200, 275
    shadow(d, cx, bottom, 62)
    d.rounded_rectangle([cx - 44, 175, cx + 44, bottom], radius=8, fill=(40, 40, 48))
    d.rectangle([cx - 44, 175, cx + 44, 195], fill=(214, 180, 120))
    d.rectangle([cx - 36, 120, cx + 36, 176], fill=(214, 180, 120))
    d.rectangle([cx - 32, 90, cx + 32, 124], fill=col)
    d.polygon([(cx - 32, 90), (cx + 32, 90), (cx + 32, 64), (cx - 6, 44)], fill=col)
    d.line([(cx - 6, 44), (cx - 32, 90)], fill=darker(col, 0.8), width=2)


def draw_perfume(d, col):
    cx, bottom = 200, 275
    shadow(d, cx, bottom, 90)
    d.rounded_rectangle([cx - 20, 58, cx + 20, 92], radius=6, fill=(214, 180, 120))
    d.rectangle([cx - 12, 90, cx + 12, 112], fill=(235, 235, 240))
    d.rounded_rectangle([cx - 78, 108, cx + 78, bottom], radius=26, fill=col)
    d.rounded_rectangle([cx - 66, 122, cx - 40, bottom - 20], radius=12, fill=tuple(min(255, v + 40) for v in col))
    d.rounded_rectangle([cx - 30, 165, cx + 56, 230], radius=8, fill=(255, 255, 255))
    d.rounded_rectangle([cx - 18, 182, cx + 44, 190], radius=3, fill=darker(col, 0.9))
    d.rounded_rectangle([cx - 6, 204, cx + 32, 209], radius=3, fill=(220, 220, 228))


def draw_compact(d, col):
    cx, cy = 200, 185
    shadow(d, cx, 270, 100)
    d.ellipse([cx - 95, cy - 80, cx + 95, cy + 85], fill=(250, 250, 252))
    d.ellipse([cx - 78, cy - 63, cx + 78, cy + 68], fill=col)
    d.ellipse([cx - 55, cy - 40, cx + 20, cy + 20], fill=tuple(min(255, v + 35) for v in col))


def draw_brush(d, col):
    cx = 200
    shadow(d, cx, 275, 70)
    d.polygon([(cx - 8, 150), (cx + 8, 150), (cx + 14, 262), (cx - 14, 262)], fill=darker(col, 0.95))
    d.rectangle([cx - 14, 120, cx + 14, 160], fill=(214, 180, 120))
    d.ellipse([cx - 34, 50, cx + 34, 140], fill=col)
    d.ellipse([cx - 20, 62, cx + 6, 100], fill=tuple(min(255, v + 40) for v in col))


def draw_sponge(d, col):
    shadow(d, 200, 262, 100)
    for dx, dy, r in ((-55, 10, 52), (55, 25, 46), (0, -25, 58)):
        d.ellipse([200 + dx - r, 175 + dy - r, 200 + dx + r, 175 + dy + r], fill=col)
    d.ellipse([170, 130, 215, 165], fill=tuple(min(255, v + 40) for v in col))


def draw_pad(d, col):
    shadow(d, 200, 268, 100)
    for i, off in enumerate((24, 12, 0)):
        d.ellipse([105 + off, 95 + off, 295 + off, 245 + off], fill=(252, 252, 252) if i else (255, 255, 255), outline=(215, 215, 225), width=3)
    d.ellipse([160, 135, 240, 205], outline=col, width=4)


def draw_device(d, col):
    cx = 200
    shadow(d, cx, 275, 80)
    d.rounded_rectangle([cx - 62, 90, cx + 62, 265], radius=40, fill=col)
    d.ellipse([cx - 44, 108, cx + 44, 196], fill=(255, 255, 255))
    d.ellipse([cx - 28, 124, cx + 28, 180], fill=darker(col, 0.92))
    d.ellipse([cx - 9, 222, cx + 9, 240], fill=(255, 255, 255))


def choose(name, category):
    n = name.lower()
    if "cọ" in n or "cây lấy nhân" in n or "con lăn" in n:
        return draw_brush
    if n.startswith("mút"):
        return draw_sponge
    if n.startswith("bông"):
        return draw_pad
    if n.startswith("máy"):
        return draw_device
    if n.startswith(("son", "dưỡng môi", "chì", "bút", "kẻ mắt", "mascara", "che khuyết điểm dạng thỏi")):
        return draw_lipstick
    if "cushion" in n or n.startswith(("phấn", "má hồng", "bảng phấn")):
        return draw_compact
    if n.startswith(("nước hoa", "xịt thơm", "set nước hoa")):
        return draw_perfume
    if n.startswith(("kem dưỡng", "kem mắt", "kem ủ", "mặt nạ", "muối tắm", "sáp", "gel chấm", "kem lót", "kem nền")):
        return draw_jar
    if any(k in n for k in ("rửa mặt", "chống nắng", "gel", "tẩy tế bào", "tẩy da chết", "kem che khuyết", "lăn khử")):
        return draw_tube
    return draw_pump_bottle


def make_image(name, category):
    top, bottom = BG.get(category, ((245, 245, 245), (225, 225, 225)))
    img = gradient(top, bottom)
    d = ImageDraw.Draw(img)
    col = accent(name, category)
    choose(name, category)(d, col)

    # tên sản phẩm ở phía dưới
    lines = textwrap.wrap(name, width=26)[:2]
    f = font(18, bold=True)
    y = 312
    for ln in lines:
        w = d.textlength(ln, font=f)
        d.text(((SIZE - w) / 2, y), ln, font=f, fill=(70, 50, 64))
        y += 26
    small = font(13)
    tag = "BeautyShop"
    d.text(((SIZE - d.textlength(tag, font=small)) / 2, 372), tag, font=small, fill=(150, 120, 140))
    return img


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    created = 0
    for name, sub, *_ in SAMPLE_PRODUCTS:
        path = os.path.join(OUT_DIR, image_name(name))
        if os.path.exists(path):  # giữ nguyên ảnh thật đã có (vd. 2 danh mục Chăm sóc da mặt, Trang điểm), chỉ tạo ảnh còn thiếu
            continue
        make_image(name, PARENT_OF[sub]).save(path, "JPEG", quality=88)
        created += 1
    print(f"Đã tạo {created} ảnh minh họa mới trong {OUT_DIR} (bỏ qua ảnh đã tồn tại)")


if __name__ == "__main__":
    main()
