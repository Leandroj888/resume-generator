from infrastructure.file_storage.controllers.specialization import Specialization
from infrastructure.file_storage.controllers.topic import Topic
from infrastructure.file_storage.controllers.common import Common
from infrastructure.file_storage.controllers.yaml import Yaml
from infrastructure.i18n.controllers.translator import Translator as t


def merge_dicts(common: dict, specific: dict, topic: dict) -> dict:
    result = common.copy()

    if specific:
        for key, value in specific.items():
            result[key] = value

    result["topic"] = {}

    if topic:
        for key, value in topic.items():
            result["topic"][key] = value
    return result

def load_yamls() -> dict:
    topics = Topic.load_all()
    files = {}
    for key, topic in topics.items():
        common = Common.load(key)
        if not common:
            continue
        
        for file_path in sorted(Specialization.list(key)):
            if "common" in file_path.stem:
                continue

            name = file_path.stem
            specific = Yaml.load_yaml(file_path)

            if not specific or not specific.get("header") or not specific.get("header").get("title"):
                print(t.translate("specifies_format_invalid", file = file_path))
                continue

            files[name] = {}
            files[name] = merge_dicts(common, specific, topic)

    return files