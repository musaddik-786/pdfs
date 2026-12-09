import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(BASE, "negative_test_package", "photos")
SRC_DIR = r"C:\Users\admin\AppData\Local\Temp\claude\a04ac825375f291c\35ba33bf-39f3-4e35-943a-e7690f5c264b\images"
os.makedirs(PHOTOS, exist_ok=True)

# Matching images (windshield damage scenario) -> converted to JPEG
mapping = {
    "1.webp": "windshield_vehicle_overview.jpg",
    "2.webp": "windshield_wide_crack_view.jpg",
    "3.webp": "windshield_closeup_star_crack.jpg",
    "4.webp": "windshield_interior_dash_view.jpg",
    "5.webp": "windshield_sensor_area_closeup.jpg",
}

for src_name, out_name in mapping.items():
    src_path = os.path.join(SRC_DIR, src_name)
    img = Image.open(src_path).convert("RGB")
    out_path = os.path.join(PHOTOS, out_name)
    img.save(out_path, "JPEG", quality=90)
    print("Saved", out_path)

# Unrelated synthetic image (for unrelated-image detection testing)
unrelated_path = os.path.join(PHOTOS, "unrelated_test_image_NOT_part_of_claim.jpg")
img = Image.new("RGB", (1200, 800), color=(230, 230, 235))
d = ImageDraw.Draw(img)
lines = [
    "SYNTHETIC NEGATIVE TEST IMAGE",
    "NOT RELATED TO THIS CLAIM",
    "",
    "This placeholder image represents an",
    "unrelated photo (e.g. interior/kitchen/other)",
    "intentionally included to test the system's",
    "unrelated-image detection for claim",
    "R2-NEG-TEST-001 (windshield glass damage).",
]
try:
    font = ImageFont.truetype("arial.ttf", 36)
    font_small = ImageFont.truetype("arial.ttf", 28)
except Exception:
    font = ImageFont.load_default()
    font_small = font

y = 150
for i, line in enumerate(lines):
    f = font if i < 2 else font_small
    color = (180, 0, 0) if i < 2 else (40, 40, 40)
    bbox = d.textbbox((0, 0), line, font=f)
    w = bbox[2] - bbox[0]
    d.text(((1200 - w) / 2, y), line, fill=color, font=f)
    y += 55

d.rectangle([20, 20, 1180, 780], outline=(180, 0, 0), width=6)
img.save(unrelated_path, "JPEG", quality=90)
print("Saved", unrelated_path)
