import sys
from PIL import Image, ImageOps

try:
    if (sys.argv[1].lower().endswith(".jpg") and sys.argv[2].lower().endswith(".jpg")) or (sys.argv[1].lower().endswith(".jpeg") and sys.argv[2].lower().endswith(".jpeg")) or (sys.argv[1].lower().endswith(".png") and sys.argv[2].lower().endswith(".png")) and len(sys.argv) == 3:
        shirt = Image.open("shirt.png")
        size = shirt.size
        photo = Image.open(sys.argv[1])
        resized_photo = ImageOps.fit(photo, size)
        resized_photo.paste(shirt, shirt)
        resized_photo.save(sys.argv[2])
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    else:
        sys.exit("Input and output have different extensions")
except IndexError:
    sys.exit("Too few comand-line arguments")
except FileNotFoundError:
    sys.exit("File does not exist")
