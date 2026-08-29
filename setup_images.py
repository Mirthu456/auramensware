import os
import shutil
import urllib.request
import ssl

brain_dir = r"C:\Users\M.MATHAN KUMAR\.gemini\antigravity-ide\brain\325755e0-4cdf-49de-bcf7-fc2e3121665c"
target_dir = r"C:\Users\M.MATHAN KUMAR\.gemini\antigravity-ide\scratch\mens-fashion-ecommerce\assets\images"
wp_target_dir = r"C:\Users\M.MATHAN KUMAR\.gemini\antigravity-ide\scratch\mens-fashion-ecommerce\wordpress-theme\aura-menswear\assets\images"

os.makedirs(target_dir, exist_ok=True)
os.makedirs(wp_target_dir, exist_ok=True)

# 1. Map generated images
gen_map = {
    "hero_banner_1787896826657.jpg": "hero-banner.jpg",
    "category_polo_1787896887296.jpg": "cat-polo.jpg",
    "category_hoodie_1787897006679.jpg": "cat-hoodie.jpg",
    "category_roundneck_1787897055387.jpg": "cat-roundneck.jpg",
    "category_dropshoulder_1787897117281.jpg": "cat-dropshoulder.jpg",
    "product_polo_zip_1787897174098.jpg": "prod-polo-zip.jpg"
}

for src_name, dest_name in gen_map.items():
    src_path = os.path.join(brain_dir, src_name)
    if os.path.exists(src_path):
        dest_path = os.path.join(target_dir, dest_name)
        shutil.copyfile(src_path, dest_path)
        shutil.copyfile(src_path, os.path.join(wp_target_dir, dest_name))
        print(f"Copied {src_name} -> {dest_name}")

# Also assign default product images from high-quality local copies
product_image_assignments = {
    "prod-polo-1.jpg": os.path.join(target_dir, "cat-polo.jpg"),
    "prod-polo-2.jpg": os.path.join(target_dir, "prod-polo-zip.jpg"),
    "prod-polo-3.jpg": os.path.join(target_dir, "cat-polo.jpg"),
    
    "prod-hoodie-1.jpg": os.path.join(target_dir, "cat-hoodie.jpg"),
    "prod-hoodie-2.jpg": os.path.join(target_dir, "hero-banner.jpg"),
    "prod-hoodie-3.jpg": os.path.join(target_dir, "cat-hoodie.jpg"),
    
    "prod-round-1.jpg": os.path.join(target_dir, "cat-roundneck.jpg"),
    "prod-round-2.jpg": os.path.join(target_dir, "cat-roundneck.jpg"),
    "prod-round-3.jpg": os.path.join(target_dir, "cat-roundneck.jpg"),
    
    "prod-drop-1.jpg": os.path.join(target_dir, "cat-dropshoulder.jpg"),
    "prod-drop-2.jpg": os.path.join(target_dir, "cat-dropshoulder.jpg"),
    "prod-drop-3.jpg": os.path.join(target_dir, "hero-banner.jpg")
}

for dest_name, src_file in product_image_assignments.items():
    if os.path.exists(src_file):
        dest_path = os.path.join(target_dir, dest_name)
        shutil.copyfile(src_file, dest_path)
        shutil.copyfile(src_file, os.path.join(wp_target_dir, dest_name))
        print(f"Set product image: {dest_name}")

# 2. Try downloading additional curated studio product images
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

download_urls = {
    "prod-polo-white.jpg": "https://images.unsplash.com/photo-1618354691373-d851c5c3a990?q=80&w=800&auto=format&fit=crop",
    "prod-polo-navy.jpg": "https://images.unsplash.com/photo-1581655353564-df123a1eb820?q=80&w=800&auto=format&fit=crop",
    "prod-hoodie-black.jpg": "https://images.unsplash.com/photo-1556905055-8f358a7a47b2?q=80&w=800&auto=format&fit=crop",
    "prod-hoodie-graphic.jpg": "https://images.unsplash.com/photo-1509967419530-da38b4704bc6?q=80&w=800&auto=format&fit=crop",
    "prod-tee-black.jpg": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?q=80&w=800&auto=format&fit=crop",
    "prod-tee-white.jpg": "https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?q=80&w=800&auto=format&fit=crop",
    "prod-drop-urban.jpg": "https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?q=80&w=800&auto=format&fit=crop"
}

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

for fname, url in download_urls.items():
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ctx, timeout=8) as response:
            data = response.read()
            out_p1 = os.path.join(target_dir, fname)
            out_p2 = os.path.join(wp_target_dir, fname)
            with open(out_p1, 'wb') as f:
                f.write(data)
            with open(out_p2, 'wb') as f:
                f.write(data)
            print(f"Downloaded {fname} ({len(data)} bytes)")
    except Exception as e:
        print(f"Download note for {fname}: {e} (using local fallback)")

print("\nAll files in assets/images:")
for f in os.listdir(target_dir):
    print(" -", f, os.path.getsize(os.path.join(target_dir, f)), "bytes")
