
## 2. grayscale_image.py
from PIL import Image

image = Image.open("input.jpg")

grayscale = image.convert("L")

grayscale.save("grayscale_output.jpg")

print("Grayscale image saved successfully")
