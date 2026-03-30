from PIL import Image

def make_favicon(input_path, output_path, size=256):
    img = Image.open(input_path).convert("RGBA")
    
    # Get bounding box of non-transparent content
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)
        
    # Make it a square by padding with transparent background
    w, h = img.size
    max_dim = max(w, h)
    
    square = Image.new("RGBA", (max_dim, max_dim), (0, 0, 0, 0))
    paste_pos = ((max_dim - w) // 2, (max_dim - h) // 2)
    square.paste(img, paste_pos)
    
    # Resize to the final size
    favicon = square.resize((size, size), Image.Resampling.LANCZOS)
    favicon.save(output_path, "PNG")
    print(f"Favicon saved to {output_path}")

if __name__ == "__main__":
    make_favicon("logo_3d_nobg.png", "assets/favicon.png")
