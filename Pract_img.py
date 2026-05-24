import os
import time
import multiprocessing
from PIL import Image

INPUT_DIR = "input_images"  
OUTPUT_DIR = "processed"

def processingKartinka(filepath):
    try:
        filename = os.path.basename(filepath)
        out_path = os.path.join(OUTPUT_DIR, f"out_{filename}")
        
        with Image.open(filepath) as img:
            img = img.transpose(Image.ROTATE_270)
            img = img.resize((800, 600), Image.Resampling.LANCZOS)
            img = img.convert('L')
            img.save(out_path)
    except Exception as e:
        print(f"Ошибка файла {filepath}: {e}")

def main():
    print("Файлы картинок")

    filesKartinki = [os.path.join(INPUT_DIR, f) for f in os.listdir(INPUT_DIR) if f.lower().endswith('.jpg')]
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    for f in os.listdir(OUTPUT_DIR):
        os.remove(os.path.join(OUTPUT_DIR, f))

    print("Тут последовательная")
    startPosled = time.time()
    
    for img_path in filesKartinki:
        processingKartinka(img_path)
        
    endPosled = time.time() - startPosled
    print(f"последовательная сработала за: {endPosled:.2f} секунд")

    for f in os.listdir(OUTPUT_DIR):
        os.remove(os.path.join(OUTPUT_DIR, f))

    print("тут паралелльность")
    startParal = time.time()
    
    with multiprocessing.Pool() as pool:
        pool.map(processingKartinka, filesKartinki)
        
    endParal = time.time() - startParal
    print(f"параллельная сработала за: {endParal:.2f} сек")

    print("чо быстрее")
    if endParal < endPosled:
        speedup = endPosled / endParal
        print(f"Параллельная быстрее последовательной в {speedup:.1f} раз")
    else:
        print("Параллельная медленнее")

if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()