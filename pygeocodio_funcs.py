"""مولّد تلقائياً — مكتبة pygeocodio لـ APL.

مكتبة geocodio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geocodio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGEOCODIO_FUNCS = {
    "جيوكوديو_بيانات_ادريس": "geocodio.data.Address",
    "جيوكوديو_بيانات_لوكاتيون": "geocodio.data.Location",
    "جيوكوديو_بيانات_لوكاتيون_كوليكتيون": "geocodio.data.LocationCollection",
    "جيوكوديو_بيانات_لوكاتيون_كوليكتيون_جلب": "geocodio.data.LocationCollection.get",
    "جيوكوديو_بيانات_لوكاتيون_كوليكتيون_قاموس": "geocodio.data.LocationCollectionDict",
    "جيوكوديو_بيانات_لوكاتيون_كوليكتيون_قاموس_جلب": "geocodio.data.LocationCollectionDict.get",
    "جيوكوديو_بيانات_لوكاتيون_كوليكتيون_وتيلس": "geocodio.data.LocationCollectionUtils",
    "جيوكوديو_بيانات_لوكاتيون_كوليكتيون_وتيلس_جلب_لوكوب_مفتاح": "geocodio.data.LocationCollectionUtils.get_lookup_key",
    "جيوكوديو_بيانات_لوكاتيون_كوليكتيون_وتيلس_يكستراكت_كوردس_مفتاح": "geocodio.data.LocationCollectionUtils.extract_coords_key",
    "جيوكوديو_كلينت_جسون_بوينتس": "geocodio.client.json_points",
    "جيوكوديو_كلينت_جيوكوديو_كلينت": "geocodio.client.GeocodioClient",
    "جيوكوديو_كلينت_جيوكوديو_كلينت_اعكس": "geocodio.client.GeocodioClient.reverse",
    "جيوكوديو_كلينت_جيوكوديو_كلينت_اعكس_بوينت": "geocodio.client.GeocodioClient.reverse_point",
    "جيوكوديو_كلينت_جيوكوديو_كلينت_باتش_اعكس": "geocodio.client.GeocodioClient.batch_reverse",
    "جيوكوديو_كلينت_جيوكوديو_كلينت_باتش_جيوكود": "geocodio.client.GeocodioClient.batch_geocode",
    "جيوكوديو_كلينت_جيوكوديو_كلينت_بارس": "geocodio.client.GeocodioClient.parse",
    "جيوكوديو_كلينت_جيوكوديو_كلينت_جيوكود": "geocodio.client.GeocodioClient.geocode",
    "جيوكوديو_كلينت_جيوكوديو_كلينت_جيوكود_ادريس": "geocodio.client.GeocodioClient.geocode_address",
    "جيوكوديو_كلينت_خطأ_ريسبونس": "geocodio.client.error_response",
    "جيوكوديو_يكسيبتيونس_جيوكوديو_اوث_خطأ": "geocodio.exceptions.GeocodioAuthError",
    "جيوكوديو_يكسيبتيونس_جيوكوديو_بيانات_خطأ": "geocodio.exceptions.GeocodioDataError",
    "جيوكوديو_يكسيبتيونس_جيوكوديو_خطأ": "geocodio.exceptions.GeocodioError",
    "جيوكوديو_يكسيبتيونس_جيوكوديو_سيرفير_خطأ": "geocodio.exceptions.GeocodioServerError",
}

PYGEOCODIO_CONSTS = {
    "جيوكوديو_كلينت_افتراضي_API_فيرسيون": "geocodio.client.DEFAULT_API_VERSION",
}

IMPORT_MODULES = ['geocodio', 'geocodio.client', 'geocodio.data', 'geocodio.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:geocodio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGEOCODIO_HELP = [
    "# pygeocodio - مكتبة geocodio للغة APL",
]

_PYGEOCODIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygeocodio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGEOCODIO_CONSTS:
        return PYGEOCODIO_CONSTS[word]
    if word in PYGEOCODIO_FUNCS:
        return PYGEOCODIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGEOCODIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGEOCODIO_TOKEN.sub(_pygeocodio_replace, text)
