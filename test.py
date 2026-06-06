import pytesseract
import os
from pathlib import Path
from dotenv import load_dotenv

from PIL import Image

load_dotenv(".env")

TESSERACT_PATH = Path(os.getenv("TESSERACT_PATH"))
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

# Tentando ler uma imagem
imagem1 = "00ca804b-0ff4-482b-9f9c-3465a9c9ce00_jpg.rf.7abc5a00b942361e290df7fe0df42d4e.jpg"
result = pytesseract.image_to_string(Image.open(imagem1))
print(result)