from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Image, HRFlowable
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from infrastructure.file_storage.controllers.picture import Picture
from infrastructure.file_storage.controllers.config import Config
from infrastructure.file_storage.controllers.processed import Processed
from infrastructure.file_storage.controllers.util import Util
from infrastructure.i18n.controllers.translator import Translator as t
from infrastructure.application.utils.filters import render_pattern

def process(image: dict, name: str, cv_data: str):
    config = Config.get()
    styles = config["styles"]
    others = config["others"]
    templates = config["templates"]
    file_path = Processed.mount_path(f"{Util.normalize_name(cv_data["name"])} {name}") 

    doc = SimpleDocTemplate(
        str(file_path),
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=1.8*cm,
        bottomMargin=1.8*cm
    )

    story = []
    header(cv_data, story, styles, image)

    for key, elements in templates.items():
        topic = cv_data.get("topic", {}).get(key)
        section_data = cv_data.get(key)

        if not topic:
            print(t.translate("topic_not_found",section = key, file = name))
            continue

        if not section_data:
            print(t.translate("section_not_found",section = key, file = name))
            continue

        if topic and section_data:
            topic_paragraph(topic, story, styles, others["LineStyle"])
            story_add(story, styles, elements, cv_data[key], cv_data)

    doc.build(story)
    return file_path


def story_add(story, styles, elements, item, cv_data):
    if isinstance(item, list):
        for obj in item:
            story_add(story, styles, elements, obj, cv_data)
        return
    text = render_pattern(elements["pattern"], item)
    story.append(Paragraph(text, styles[elements["style"]]))

    detail_blocks = find_all_details_blocks(elements)

    for key, detail in detail_blocks.items():

        connection = detail["connection"]
        item_id = item.get(connection)
        details_by_id = {
            d[connection]: d
            for d in cv_data.get(key, [])
        }

        if not item_id:
            continue

        items = details_by_id.get(item_id, [])

        if not items:
            continue

        story_add(story, styles, elements[key], items, cv_data)


def find_all_details_blocks(config: dict) -> dict[str, dict]:
    return {
        key: value
        for key, value in config.items()
        if isinstance(value, dict) and "connection" in value
    }

def header(cv_data: dict, story: dict, styles: dict, photo: Image):
    if cv_data["name"] == "Example John Doe":
        photo = Picture.example_profile()

    social = ""
    if contact := cv_data.get("contact"):
        social = " | ".join(str(value) for value in contact.values() if value)

    header_element = []
    header_element.append(Paragraph(cv_data["name"], styles["NameStyle"]))
    header_element.append(Paragraph(cv_data["header"]["title"], styles["TitleStyle"]))
    header_element.append(Paragraph(social, styles["SocialStyle"]))

    if photo:
        header_table = Table(
            [[photo, header_element]],
            colWidths=[3.0*cm, 12.5*cm]
        )
    else:
        header_table = Table(
            [[header_element]],
            colWidths=[15.5*cm]
        )

    header_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))

    story.append(header_table)


def topic_paragraph(topic: str, story: dict, styles: dict, line: dict):
    story.append(Paragraph(topic, styles["TopicStyle"]))
    story.append(HRFlowable(**line))