"""مولّد تلقائياً — مكتبة simple_dwd_weatherforecast لـ APL.

مكتبة simple_dwd_weatherforecast للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simple_dwd_weatherforecast، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLE_DWD_WEATHERFORECAST_FUNCS = {
    "سيمبل_دود_ويثيرفوريكاست_باسيماب_أساس_طبّق": "simple_dwd_weatherforecast.basemap.BaseMap",
    "سيمبل_دود_ويثيرفوريكاست_باسيماب_أساس_طبّق_ابلي": "simple_dwd_weatherforecast.basemap.BaseMap.apply",
    "سيمبل_دود_ويثيرفوريكاست_باسيماب_أساس_طبّق_جلب_يماج": "simple_dwd_weatherforecast.basemap.BaseMap.get_image",
    "سيمبل_دود_ويثيرفوريكاست_باسيماب_أساس_طبّق_ستيل": "simple_dwd_weatherforecast.basemap.BaseMapStyle",
    "سيمبل_دود_ويثيرفوريكاست_باسيماب_أساس_طبّق_نوت_افيلابل_خطأ": "simple_dwd_weatherforecast.basemap.BaseMapNotAvailableError",
    "سيمبل_دود_ويثيرفوريكاست_باسيماب_اتريبوتيون": "simple_dwd_weatherforecast.basemap.attribution",
    "سيمبل_دود_ويثيرفوريكاست_باسيماب_ينفيرت_ليغتنيس": "simple_dwd_weatherforecast.basemap.invert_lightness",
    "سيمبل_دود_ويثيرفوريكاست_دودرادار_DWD_رادار": "simple_dwd_weatherforecast.dwdradar.DWDRadar",
    "سيمبل_دود_ويثيرفوريكاست_دودرادار_DWD_رادار_جلب_التالي_بريسيبيتاتيون": "simple_dwd_weatherforecast.dwdradar.DWDRadar.get_next_precipitation",
    "سيمبل_دود_ويثيرفوريكاست_دودرادار_DWD_رادار_جلب_بريسيبيتاتيون_التالي_5_دقائق": "simple_dwd_weatherforecast.dwdradar.DWDRadar.get_precipitation_next_5_minutes",
    "سيمبل_دود_ويثيرفوريكاست_دودرادار_DWD_رادار_جلب_بريسيبيتاتيون_قيم": "simple_dwd_weatherforecast.dwdradar.DWDRadar.get_precipitation_values",
    "سيمبل_دود_ويثيرفوريكاست_دودرادار_DWD_رادار_جلب_كورينت_بريسيبيتاتيون": "simple_dwd_weatherforecast.dwdradar.DWDRadar.get_current_precipitation",
    "سيمبل_دود_ويثيرفوريكاست_دودرادار_DWD_رادار_حدّث": "simple_dwd_weatherforecast.dwdradar.DWDRadar.update",
    "سيمبل_دود_ويثيرفوريكاست_دودرادار_رادار_نوت_افيلابل_خطأ": "simple_dwd_weatherforecast.dwdradar.RadarNotAvailableError",
    "سيمبل_دود_ويثيرفوريكاست_دودرادار_نوت_ين_اري_خطأ": "simple_dwd_weatherforecast.dwdradar.NotInAreaError",
    "سيمبل_دود_ويثيرفوريكاست_دودفير_بارس_ستاتيون_قائمة": "simple_dwd_weatherforecast.dwdfire.parse_station_list",
    "سيمبل_دود_ويثيرفوريكاست_دودفير_بارس_سيريس": "simple_dwd_weatherforecast.dwdfire.parse_series",
    "سيمبل_دود_ويثيرفوريكاست_دودفير_حمّل_ستاتيونس": "simple_dwd_weatherforecast.dwdfire.load_stations",
    "سيمبل_دود_ويثيرفوريكاست_دودفير_دونلود_فير_فهرس": "simple_dwd_weatherforecast.dwdfire.download_fire_index",
    "سيمبل_دود_ويثيرفوريكاست_دودفير_نيريست_ستاتيون_يد": "simple_dwd_weatherforecast.dwdfire.nearest_station_id",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_بوت_عند_باسيماب": "simple_dwd_weatherforecast.dwdmap.put_on_basemap",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_جلب_جيرماني": "simple_dwd_weatherforecast.dwdmap.get_germany",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_جلب_طبّق": "simple_dwd_weatherforecast.dwdmap.get_map",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_جلب_فروم_لوكاتيون": "simple_dwd_weatherforecast.dwdmap.get_from_location",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_جلب_وقت_آخر_5_أدنى": "simple_dwd_weatherforecast.dwdmap.get_time_last_5_min",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_جيرماني_باونداريس": "simple_dwd_weatherforecast.dwdmap.germany_boundaries",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_دراو_ماركير": "simple_dwd_weatherforecast.dwdmap.draw_marker",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_قسّم_باسيماب": "simple_dwd_weatherforecast.dwdmap.split_basemap",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_ماركير": "simple_dwd_weatherforecast.dwdmap.Marker",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_ماركير_شاب": "simple_dwd_weatherforecast.dwdmap.MarkerShape",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_ويثير_باكجراوند_طبّق_نوع": "simple_dwd_weatherforecast.dwdmap.WeatherBackgroundMapType",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_ويثير_طبّق_نوع": "simple_dwd_weatherforecast.dwdmap.WeatherMapType",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_يماج_باونداريس": "simple_dwd_weatherforecast.dwdmap.ImageBoundaries",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_يماج_لوب": "simple_dwd_weatherforecast.dwdmap.ImageLoop",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_يماج_لوب_جلب_يماجيس": "simple_dwd_weatherforecast.dwdmap.ImageLoop.get_images",
    "سيمبل_دود_ويثيرفوريكاست_دودماب_يماج_لوب_حدّث": "simple_dwd_weatherforecast.dwdmap.ImageLoop.update",
}

SIMPLE_DWD_WEATHERFORECAST_CONSTS = {
    "سيمبل_دود_ويثيرفوريكاست_باسيماب_باسيماب_URL": "simple_dwd_weatherforecast.basemap.BASEMAP_URL",
    "سيمبل_دود_ويثيرفوريكاست_دودرادار_RADAR_URL": "simple_dwd_weatherforecast.dwdradar.RADAR_URL",
    "سيمبل_دود_ويثيرفوريكاست_دودفير_BASE_URL": "simple_dwd_weatherforecast.dwdfire.BASE_URL",
}

IMPORT_MODULES = ['simple_dwd_weatherforecast', 'simple_dwd_weatherforecast.basemap', 'simple_dwd_weatherforecast.dwdfire', 'simple_dwd_weatherforecast.dwdmap', 'simple_dwd_weatherforecast.dwdradar']
IMPORT_CHECK = r"(?<![\w.])(?:simple_dwd_weatherforecast)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLE_DWD_WEATHERFORECAST_HELP = [
    "# simple_dwd_weatherforecast - مكتبة simple_dwd_weatherforecast للغة APL",
]

_SIMPLE_DWD_WEATHERFORECAST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simple_dwd_weatherforecast_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLE_DWD_WEATHERFORECAST_CONSTS:
        return SIMPLE_DWD_WEATHERFORECAST_CONSTS[word]
    if word in SIMPLE_DWD_WEATHERFORECAST_FUNCS:
        return SIMPLE_DWD_WEATHERFORECAST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLE_DWD_WEATHERFORECAST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLE_DWD_WEATHERFORECAST_TOKEN.sub(_simple_dwd_weatherforecast_replace, text)
