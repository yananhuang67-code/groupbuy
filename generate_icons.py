from PIL import Image, ImageDraw, ImageFont
import os

os.makedirs('icons', exist_ok=True)

sizes = [120, 152, 180, 192, 512]

for size in sizes:
    img = Image.new('RGB', (size, size), '#1D9E75')
    draw = ImageDraw.Draw(img)
    
    # Rounded rect background already from fill
    # Draw text
    font_size = int(size * 0.45)
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', font_size)
    except:
        font = ImageFont.load_default()
    
    text = '🛒'
    # Fallback to text if emoji not supported
    try:
        bbox = draw.textbbox((0,0), text, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        draw.text(((size-w)//2, (size-h)//2 - bbox[1]), text, fill='white', font=font)
    except:
        text = 'GB'
        try:
            bbox = draw.textbbox((0,0), text, font=font)
            w = bbox[2] - bbox[0]
            h = bbox[3] - bbox[1]
        except:
            w, h = font_size, font_size
        draw.text(((size-w)//2, (size-h)//2), text, fill='white', font=font)
    
    img.save(f'icons/icon-{size}.png')
    print(f'Created icon-{size}.png')

print('All icons generated!')
