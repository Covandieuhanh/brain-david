# contact-sheet.py <thư mục ảnh> …: ghép ảnh slide-*.png trong từng thư mục thành bảng xem nhanh contact-sheet-N.png, mỗi bảng bốn trang.
from PIL import Image
import glob, sys
for directory in sys.argv[1:]:
    image_paths = sorted(glob.glob(f'{directory}/slide-*.png')); images = [Image.open(image_path).convert('RGB') for image_path in image_paths]
    width, height = 800, 450
    for start in range(0, len(images), 4):
        chunk = images[start:start + 4]; row_count = (len(chunk) + 1) // 2
        sheet = Image.new('RGB', (2 * width + 10, row_count * (height + 10)), 'white')
        for index, image in enumerate(chunk): sheet.paste(image.resize((width, height)), ((index % 2) * (width + 10), (index // 2) * (height + 10)))
        sheet.save(f'{directory}/contact-sheet-{start // 4 + 1}.png')
    print(directory, len(images))
