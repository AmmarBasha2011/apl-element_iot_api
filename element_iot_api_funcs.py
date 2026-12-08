"""مولّد تلقائياً — مكتبة element_iot_api لـ APL.

مكتبة element للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية element، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ELEMENT_IOT_API_FUNCS = {
    "يليمينت_بارسيرس_ATM_41_ميسوريمينت": "element.parsers.ATM41Measurement",
    "يليمينت_بارسيرس_BLG_ميسوريمينت": "element.parsers.BLGMeasurement",
    "يليمينت_بارسيرس_SHT_35_ميسوريمينت": "element.parsers.SHT35Measurement",
    "يليمينت_بارسيرس_بارام_ريدينج": "element.parsers.ParamReading",
    "يليمينت_بارسيرس_ديكود_ATM41": "element.parsers.decode_ATM41",
    "يليمينت_بارسيرس_ديكود_BLG": "element.parsers.decode_BLG",
    "يليمينت_بارسيرس_ديكود_STH35": "element.parsers.decode_STH35",
    "يليمينت_بارسيرس_سينسور_كونتينير": "element.parsers.SensorContainer",
    "يليمينت_ستشيماس_ATM_41_بيانات": "element.schemas.ATM41Data",
    "يليمينت_ستشيماس_BLG_بيانات": "element.schemas.BLGData",
    "يليمينت_ستشيماس_SHT_35_بيانات": "element.schemas.SHT35Data",
    "يليمينت_ستشيماس_إحصاءات": "element.schemas.Stats",
    "يليمينت_ستشيماس_ابي_ريتورن": "element.schemas.ApiReturn",
    "يليمينت_ستشيماس_باكيت": "element.schemas.Packet",
    "يليمينت_ستشيماس_باكيت_ينتيرفال": "element.schemas.PacketInterval",
    "يليمينت_ستشيماس_جاتيوي_إحصاءات": "element.schemas.GatewayStats",
    "يليمينت_ستشيماس_ديفيك": "element.schemas.Device",
    "يليمينت_ستشيماس_ريجيون_ميتا": "element.schemas.RegionMeta",
    "يليمينت_ستشيماس_ريدينج": "element.schemas.Reading",
    "يليمينت_ستشيماس_سيسيون_كونتيكست": "element.schemas.SessionContext",
    "يليمينت_ستشيماس_فولدير": "element.schemas.Folder",
    "يليمينت_ستشيماس_لوكاتيون": "element.schemas.Location",
    "يليمينت_ستشيماس_ميتا": "element.schemas.Meta",
    "يليمينت_ستشيماس_وبتس": "element.schemas.Opts",
    "يليمينت_ستشيماس_ينتيرفاك": "element.schemas.Interface",
    "يليمينت_يليمينت_ابي_يليمينت_ابي": "element.element_api.ElementApi",
    "يليمينت_يليمينت_ابي_يليمينت_ابي_ادريس_فروم_ديسينتلاب_يد": "element.element_api.ElementApi.address_from_decentlab_id",
    "يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_باكيتس": "element.element_api.ElementApi.get_packets",
    "يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_ديفيسيس": "element.element_api.ElementApi.get_devices",
    "يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_ديفيك": "element.element_api.ElementApi.get_device",
    "يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_ديفيك_ادريسيس": "element.element_api.ElementApi.get_device_addresses",
    "يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_ريدينجس": "element.element_api.ElementApi.get_readings",
    "يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_فولدير_سلوجس": "element.element_api.ElementApi.get_folder_slugs",
    "يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_فولديرس": "element.element_api.ElementApi.get_folders",
    "يليمينت_يليمينت_ابي_يليمينت_ابي_ديسينتلاب_يد_فروم_ادريس": "element.element_api.ElementApi.decentlab_id_from_address",
}

ELEMENT_IOT_API_CONSTS = {
}

IMPORT_MODULES = ['element', 'element.element_api', 'element.parsers', 'element.schemas']
IMPORT_CHECK = r"(?<![\w.])(?:element)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ELEMENT_IOT_API_HELP = [
    "# element_iot_api - مكتبة element للغة APL",
]

_ELEMENT_IOT_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _element_iot_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ELEMENT_IOT_API_CONSTS:
        return ELEMENT_IOT_API_CONSTS[word]
    if word in ELEMENT_IOT_API_FUNCS:
        return ELEMENT_IOT_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ELEMENT_IOT_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ELEMENT_IOT_API_TOKEN.sub(_element_iot_api_replace, text)
