from io import BytesIO
from PIL import Image
from pathlib import Path
from reportlab.lib.units import cm
from reportlab.platypus import Image as RLImage
from infrastructure.file_storage.controllers.config import Config
from infrastructure.file_storage.services.picture import mount_path
from infrastructure.i18n.controllers.translator import Translator as t


def process_image() -> RLImage | None:
    config = Config.get()
    if config["picture"]["file"] == None:
        return None
    
    path_img = Path(config["picture"]["file"])
    if path_img.parts[0] != "assets":
        path_img = mount_path(config["picture"]["file"])
    
    path_img = mount_path(config["picture"]["file"])
    
    
    if not path_img.exists():
        print(t.translate("photo_not_found", path=str(path_img)))
        return None
    
    img = Image.open(str(path_img))

    # Get dimensions
    width, height = img.size

    # Define a centered crop focusing on face area (portrait-style)
    # This is just an approximate sketch
    crop_width = int(width * config["picture"]["zoom"])
    crop_height = int(height * config["picture"]["zoom"])

    left = ((width - crop_width) // 2) * config["picture"]["left"]
    top = int(height * config["picture"]["top"])
    right = left + crop_width
    bottom = top + crop_height

    cropped = img.crop((left, top, right, bottom))

    final = cropped.resize((600, 800))

    buffer = BytesIO()
    final.save(buffer, format="PNG")
    buffer.seek(0)
    img = RLImage(
        buffer,
        width=2.3 * cm,
        height=3.0 * cm 
    )

    return img