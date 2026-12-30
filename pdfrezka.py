from pypdf import PdfReader
import os

pdf_path = "angemlectures.pdf"
out_dir = "angem/images"
os.makedirs(out_dir, exist_ok=True)

reader = PdfReader(pdf_path)
counter = 1

for page in reader.pages:
    # Извлекаем все картинки со страницы
    imgs = list(page.images)
    
    # Если на листе 2 картинки, в PDF они обычно записаны в порядке добавления (верхняя, затем нижняя),
    # поэтому переворачиваем список, чтобы нижний разворот шел первым
    if len(imgs) > 1:
        imgs.reverse()
        
    for img_file in imgs:
        ext = os.path.splitext(img_file.name)[1] or ".jpg"
        filename = f"{counter:03d}{ext}"
        with open(os.path.join(out_dir, filename), "wb") as f:
            f.write(img_file.data)
        counter += 1

print(f"Готово! Извлечено и упорядочено разворотов: {counter - 1}")
