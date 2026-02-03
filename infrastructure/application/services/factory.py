from pathlib import Path
from infrastructure.application.services.handler_yaml import load_yamls
from infrastructure.application.services.process_image import process_image
from infrastructure.application.services.render import process
from infrastructure.file_storage.controllers.processed import Processed
from infrastructure.i18n.controllers.translator import Translator as t


def all() -> list[Path]:
    Processed.delete()
    image = process_image()
    outputs = []
    datas = load_yamls()
    for name, data in datas.items():
        output = process(image, name, data)
        outputs.append(output)

    print(t.translate("process_completed"))
    return outputs
