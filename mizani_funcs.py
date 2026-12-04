"""مولّد تلقائياً — مكتبة mizani لـ APL.

مكتبة mizani للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mizani، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MIZANI_FUNCS = {
    "ميزاني_باليتيس_ابس_اري": "mizani.palettes.abs_area",
    "ميزاني_باليتيس_اري_بال": "mizani.palettes.area_pal",
    "ميزاني_باليتيس_بريوير_بال": "mizani.palettes.brewer_pal",
    "ميزاني_باليتيس_جرادينت_ن_بال": "mizani.palettes.gradient_n_pal",
    "ميزاني_باليتيس_جري_بال": "mizani.palettes.grey_pal",
    "ميزاني_باليتيس_ديساتورات_بال": "mizani.palettes.desaturate_pal",
    "ميزاني_باليتيس_ريسكال_بال": "mizani.palettes.rescale_pal",
    "ميزاني_باليتيس_كريون_باليت": "mizani.palettes.crayon_palette",
    "ميزاني_باليتيس_كسكد_باليت": "mizani.palettes.xkcd_palette",
    "ميزاني_باليتيس_كماب_بال": "mizani.palettes.cmap_pal",
    "ميزاني_باليتيس_كماب_د_بال": "mizani.palettes.cmap_d_pal",
    "ميزاني_باليتيس_كوبيهيليكس_بال": "mizani.palettes.cubehelix_pal",
    "ميزاني_باليتيس_لاشيء_بال": "mizani.palettes.none_pal",
    "ميزاني_باليتيس_مانوال_بال": "mizani.palettes.manual_pal",
    "ميزاني_باليتيس_هسلوف_باليت": "mizani.palettes.hsluv_palette",
    "ميزاني_باليتيس_هلس_بال": "mizani.palettes.hls_pal",
    "ميزاني_باليتيس_هلس_باليت": "mizani.palettes.hls_palette",
    "ميزاني_باليتيس_هوي_بال": "mizani.palettes.hue_pal",
    "ميزاني_باليتيس_يدينتيتي_بال": "mizani.palettes.identity_pal",
    "ميزاني_باوندس_ريسكال": "mizani.bounds.rescale",
    "ميزاني_باوندس_ريسكال_أقصى": "mizani.bounds.rescale_max",
    "ميزاني_باوندس_ريسكال_ميد": "mizani.bounds.rescale_mid",
    "ميزاني_باوندس_زيرو_مدى": "mizani.bounds.zero_range",
    "ميزاني_باوندس_سكويش": "mizani.bounds.squish",
    "ميزاني_باوندس_سكويش_ينفينيت": "mizani.bounds.squish_infinite",
    "ميزاني_باوندس_سينسور": "mizani.bounds.censor",
    "ميزاني_باوندس_يكسباند_مدى": "mizani.bounds.expand_range",
    "ميزاني_باوندس_يكسباند_مدى_مميز": "mizani.bounds.expand_range_distinct",
    "ميزاني_بريكس_بريكس_تاريخ": "mizani.breaks.breaks_date",
    "ميزاني_بريكس_بريكس_تاريخ_ويدث": "mizani.breaks.breaks_date_width",
    "ميزاني_بريكس_بريكس_سجل": "mizani.breaks.breaks_log",
    "ميزاني_بريكس_بريكس_سيملوج": "mizani.breaks.breaks_symlog",
    "ميزاني_بريكس_بريكس_فرق_زمني": "mizani.breaks.breaks_timedelta",
    "ميزاني_بريكس_بريكس_فرق_زمني_ويدث": "mizani.breaks.breaks_timedelta_width",
    "ميزاني_بريكس_بريكس_ويدث": "mizani.breaks.breaks_width",
    "ميزاني_بريكس_بريكس_يكستينديد": "mizani.breaks.breaks_extended",
    "ميزاني_بريكس_بريكس_يكستينديد_دينسيتي": "mizani.breaks.breaks_extended.density",
    "ميزاني_بريكس_بريكس_يكستينديد_دينسيتي_أقصى": "mizani.breaks.breaks_extended.density_max",
    "ميزاني_بريكس_بريكس_يكستينديد_سيمبليسيتي": "mizani.breaks.breaks_extended.simplicity",
    "ميزاني_بريكس_بريكس_يكستينديد_سيمبليسيتي_أقصى": "mizani.breaks.breaks_extended.simplicity_max",
    "ميزاني_بريكس_بريكس_يكستينديد_كوفيراج": "mizani.breaks.breaks_extended.coverage",
    "ميزاني_بريكس_بريكس_يكستينديد_كوفيراج_أقصى": "mizani.breaks.breaks_extended.coverage_max",
    "ميزاني_بريكس_بريكس_يكستينديد_ليجيبيليتي": "mizani.breaks.breaks_extended.legibility",
    "ميزاني_بريكس_مينور_بريكس": "mizani.breaks.minor_breaks",
    "ميزاني_بريكس_مينور_بريكس_ترانس": "mizani.breaks.minor_breaks_trans",
    "ميزاني_ترانسفورمس_اتانه_ترانس": "mizani.transforms.atanh_trans",
    "ميزاني_ترانسفورمس_اتانه_ترانس_ترانسفورم": "mizani.transforms.atanh_trans.transform",
    "ميزاني_ترانسفورمس_اتانه_ترانس_ينفيرس": "mizani.transforms.atanh_trans.inverse",
    "ميزاني_ترانسفورمس_اسن_ترانس": "mizani.transforms.asn_trans",
    "ميزاني_ترانسفورمس_اسن_ترانس_ترانسفورم": "mizani.transforms.asn_trans.transform",
    "ميزاني_ترانسفورمس_اسن_ترانس_ينفيرس": "mizani.transforms.asn_trans.inverse",
    "ميزاني_ترانسفورمس_اعكس_ترانس": "mizani.transforms.reverse_trans",
    "ميزاني_ترانسفورمس_اعكس_ترانس_ترانسفورم": "mizani.transforms.reverse_trans.transform",
    "ميزاني_ترانسفورمس_اعكس_ترانس_ينفيرس": "mizani.transforms.reverse_trans.inverse",
    "ميزاني_ترانسفورمس_بد_فرق_زمني_ترانس": "mizani.transforms.pd_timedelta_trans",
    "ميزاني_ترانسفورمس_بروبابيليتي_ترانس": "mizani.transforms.probability_trans",
    "ميزاني_ترانسفورمس_بروبابيليتي_ترانس_ترانسفورم": "mizani.transforms.probability_trans.transform",
    "ميزاني_ترانسفورمس_بروبابيليتي_ترانس_ينفيرس": "mizani.transforms.probability_trans.inverse",
    "ميزاني_ترانسفورمس_بروبيت_ترانس": "mizani.transforms.probit_trans",
    "ميزاني_ترانسفورمس_بسيودو_سجل_ترانس": "mizani.transforms.pseudo_log_trans",
    "ميزاني_ترانسفورمس_بسيودو_سجل_ترانس_ترانسفورم": "mizani.transforms.pseudo_log_trans.transform",
    "ميزاني_ترانسفورمس_بسيودو_سجل_ترانس_مينور_بريكس": "mizani.transforms.pseudo_log_trans.minor_breaks",
    "ميزاني_ترانسفورمس_بسيودو_سجل_ترانس_ينفيرس": "mizani.transforms.pseudo_log_trans.inverse",
    "ميزاني_ترانسفورمس_بوكسكوكس_ترانس": "mizani.transforms.boxcox_trans",
    "ميزاني_ترانسفورمس_بوكسكوكس_ترانس_ترانسفورم": "mizani.transforms.boxcox_trans.transform",
    "ميزاني_ترانسفورمس_بوكسكوكس_ترانس_ينفيرس": "mizani.transforms.boxcox_trans.inverse",
    "ميزاني_ترانسفورمس_تاريخ_ووقت_ترانس": "mizani.transforms.datetime_trans",
    "ميزاني_ترانسفورمس_تاريخ_ووقت_ترانس_ترانسفورم": "mizani.transforms.datetime_trans.transform",
    "ميزاني_ترانسفورمس_تاريخ_ووقت_ترانس_ديف_نوع_إلى_نوم": "mizani.transforms.datetime_trans.diff_type_to_num",
    "ميزاني_ترانسفورمس_تاريخ_ووقت_ترانس_ينفيرس": "mizani.transforms.datetime_trans.inverse",
    "ميزاني_ترانسفورمس_ترانس": "mizani.transforms.trans",
    "ميزاني_ترانسفورمس_ترانس_بريكس": "mizani.transforms.trans.breaks",
    "ميزاني_ترانسفورمس_ترانس_ترانسفورم": "mizani.transforms.trans.transform",
    "ميزاني_ترانسفورمس_ترانس_جديد": "mizani.transforms.trans_new",
    "ميزاني_ترانسفورمس_ترانس_ديف_نوع_إلى_نوم": "mizani.transforms.trans.diff_type_to_num",
    "ميزاني_ترانسفورمس_ترانس_فورمات": "mizani.transforms.trans.format",
    "ميزاني_ترانسفورمس_ترانس_مينور_بريكس": "mizani.transforms.trans.minor_breaks",
    "ميزاني_ترانسفورمس_ترانس_ينفيرس": "mizani.transforms.trans.inverse",
    "ميزاني_ترانسفورمس_جيترانس": "mizani.transforms.gettrans",
    "ميزاني_ترانسفورمس_ريسيبروكال_ترانس": "mizani.transforms.reciprocal_trans",
    "ميزاني_ترانسفورمس_ريسيبروكال_ترانس_ترانسفورم": "mizani.transforms.reciprocal_trans.transform",
    "ميزاني_ترانسفورمس_ريسيبروكال_ترانس_ينفيرس": "mizani.transforms.reciprocal_trans.inverse",
    "ميزاني_ترانسفورمس_سجل_10_ترانس": "mizani.transforms.log10_trans",
    "ميزاني_ترانسفورمس_سجل_1_ب_ترانس": "mizani.transforms.log1p_trans",
    "ميزاني_ترانسفورمس_سجل_1_ب_ترانس_ترانسفورم": "mizani.transforms.log1p_trans.transform",
    "ميزاني_ترانسفورمس_سجل_1_ب_ترانس_ينفيرس": "mizani.transforms.log1p_trans.inverse",
    "ميزاني_ترانسفورمس_سجل_2_ترانس": "mizani.transforms.log2_trans",
    "ميزاني_ترانسفورمس_سجل_ترانس": "mizani.transforms.log_trans",
    "ميزاني_ترانسفورمس_سجل_ترانس_ترانسفورم": "mizani.transforms.log_trans.transform",
    "ميزاني_ترانسفورمس_سجل_ترانس_ينفيرس": "mizani.transforms.log_trans.inverse",
    "ميزاني_ترانسفورمس_سقرت_ترانس": "mizani.transforms.sqrt_trans",
    "ميزاني_ترانسفورمس_سقرت_ترانس_ترانسفورم": "mizani.transforms.sqrt_trans.transform",
    "ميزاني_ترانسفورمس_سقرت_ترانس_ينفيرس": "mizani.transforms.sqrt_trans.inverse",
    "ميزاني_ترانسفورمس_سيملوج_ترانس": "mizani.transforms.symlog_trans",
    "ميزاني_ترانسفورمس_سيملوج_ترانس_ترانسفورم": "mizani.transforms.symlog_trans.transform",
    "ميزاني_ترانسفورمس_سيملوج_ترانس_ينفيرس": "mizani.transforms.symlog_trans.inverse",
    "ميزاني_ترانسفورمس_فرق_زمني_ترانس": "mizani.transforms.timedelta_trans",
    "ميزاني_ترانسفورمس_فرق_زمني_ترانس_ترانسفورم": "mizani.transforms.timedelta_trans.transform",
    "ميزاني_ترانسفورمس_فرق_زمني_ترانس_ديف_نوع_إلى_نوم": "mizani.transforms.timedelta_trans.diff_type_to_num",
    "ميزاني_ترانسفورمس_فرق_زمني_ترانس_ينفيرس": "mizani.transforms.timedelta_trans.inverse",
    "ميزاني_ترانسفورمس_لوجيت_ترانس": "mizani.transforms.logit_trans",
    "ميزاني_ترانسفورمس_مودولوس_ترانس": "mizani.transforms.modulus_trans",
    "ميزاني_ترانسفورمس_مودولوس_ترانس_ترانسفورم": "mizani.transforms.modulus_trans.transform",
    "ميزاني_ترانسفورمس_مودولوس_ترانس_ينفيرس": "mizani.transforms.modulus_trans.inverse",
    "ميزاني_ترانسفورمس_يدينتيتي_ترانس": "mizani.transforms.identity_trans",
    "ميزاني_ترانسفورمس_يدينتيتي_ترانس_ترانسفورم": "mizani.transforms.identity_trans.transform",
    "ميزاني_ترانسفورمس_يدينتيتي_ترانس_ينفيرس": "mizani.transforms.identity_trans.inverse",
    "ميزاني_ترانسفورمس_يكسب_ترانس": "mizani.transforms.exp_trans",
    "ميزاني_ترانسفورمس_يكسب_ترانس_ترانسفورم": "mizani.transforms.exp_trans.transform",
    "ميزاني_ترانسفورمس_يكسب_ترانس_ينفيرس": "mizani.transforms.exp_trans.inverse",
    "ميزاني_سكال_سكال_ديسكريت": "mizani.scale.scale_discrete",
    "ميزاني_سكال_سكال_ديسكريت_ابلي": "mizani.scale.scale_discrete.apply",
    "ميزاني_سكال_سكال_ديسكريت_ترين": "mizani.scale.scale_discrete.train",
    "ميزاني_سكال_سكال_ديسكريت_طبّق": "mizani.scale.scale_discrete.map",
    "ميزاني_سكال_سكال_كونتينواوس": "mizani.scale.scale_continuous",
    "ميزاني_سكال_سكال_كونتينواوس_ابلي": "mizani.scale.scale_continuous.apply",
    "ميزاني_سكال_سكال_كونتينواوس_ترين": "mizani.scale.scale_continuous.train",
    "ميزاني_سكال_سكال_كونتينواوس_طبّق": "mizani.scale.scale_continuous.map",
    "ميزاني_لابيلس_ترتيبي": "mizani.labels.ordinal",
    "ميزاني_لابيلس_لابيل_بايتات": "mizani.labels.label_bytes",
    "ميزاني_لابيلس_لابيل_بفالوي": "mizani.labels.label_pvalue",
    "ميزاني_لابيلس_لابيل_بيرسينت": "mizani.labels.label_percent",
    "ميزاني_لابيلس_لابيل_تاريخ": "mizani.labels.label_date",
    "ميزاني_لابيلس_لابيل_ترتيبي": "mizani.labels.label_ordinal",
    "ميزاني_لابيلس_لابيل_رقم": "mizani.labels.label_number",
    "ميزاني_لابيلس_لابيل_سجل": "mizani.labels.label_log",
    "ميزاني_لابيلس_لابيل_علمي": "mizani.labels.label_scientific",
    "ميزاني_لابيلس_لابيل_فاصلة": "mizani.labels.label_comma",
    "ميزاني_لابيلس_لابيل_فرق_زمني": "mizani.labels.label_timedelta",
    "ميزاني_لابيلس_لابيل_كورينسي": "mizani.labels.label_currency",
    "ميزاني_لابيلس_لابيل_كوستوم": "mizani.labels.label_custom",
    "ميزاني_وتيلس_أدنى_أقصى": "mizani.utils.min_max",
    "ميزاني_وتيلس_بريسيسيون": "mizani.utils.precision",
    "ميزاني_وتيلس_تريم_بريكس": "mizani.utils.trim_breaks",
    "ميزاني_وتيلس_جلب_تيميزون": "mizani.utils.get_timezone",
    "ميزاني_وتيلس_جلب_كاتيجوريس": "mizani.utils.get_categories",
    "ميزاني_وتيلس_جلب_كومون_ينتيرفال": "mizani.utils.get_common_interval",
    "ميزاني_وتيلس_جلب_نول_قيمة": "mizani.utils.get_null_value",
    "ميزاني_وتيلس_راوند_أي": "mizani.utils.round_any",
    "ميزاني_وتيلس_سام_سجل_10_وردير_من_ماجنيتود": "mizani.utils.same_log10_order_of_magnitude",
    "ميزاني_وتيلس_سجل": "mizani.utils.log",
    "ميزاني_وتيلس_طابق": "mizani.utils.match",
    "ميزاني_وتيلس_فوروارد_فيل": "mizani.utils.forward_fill",
    "ميزاني_وتيلس_هل_فيكتور": "mizani.utils.is_vector",
    "ميزاني_وتيلس_يدينتيتي": "mizani.utils.identity",
    "ميزاني_وتيلس_يملك_دتيب": "mizani.utils.has_dtype",
    "ميزاني_وتيلس_ين_ليميتس": "mizani.utils.in_limits",
}

MIZANI_CONSTS = {
    "ميزاني_باليتيس_TYPE_تشيكينج": "mizani.palettes.TYPE_CHECKING",
    "ميزاني_باوندس_TYPE_تشيكينج": "mizani.bounds.TYPE_CHECKING",
    "ميزاني_باوندس_يبسيلون": "mizani.bounds.EPSILON",
    "ميزاني_بريكس_TYPE_تشيكينج": "mizani.breaks.TYPE_CHECKING",
    "ميزاني_ترانسفورمس_TYPE_تشيكينج": "mizani.transforms.TYPE_CHECKING",
    "ميزاني_ترانسفورمس_ماكسير": "mizani.transforms.MAXYEAR",
    "ميزاني_ترانسفورمس_مينير": "mizani.transforms.MINYEAR",
    "ميزاني_تيبينج_TYPE_تشيكينج": "mizani.typing.TYPE_CHECKING",
    "ميزاني_سكال_TYPE_تشيكينج": "mizani.scale.TYPE_CHECKING",
    "ميزاني_سكال_ديسكريت_KINDS": "mizani.scale.DISCRETE_KINDS",
    "ميزاني_سكال_كونتينواوس_KINDS": "mizani.scale.CONTINUOUS_KINDS",
    "ميزاني_لابيلس_TYPE_تشيكينج": "mizani.labels.TYPE_CHECKING",
    "ميزاني_وتيلس_ABS_TOL": "mizani.utils.ABS_TOL",
    "ميزاني_وتيلس_TYPE_تشيكينج": "mizani.utils.TYPE_CHECKING",
    "ميزاني_وتيلس_ديسكريت_KINDS": "mizani.utils.DISCRETE_KINDS",
    "ميزاني_وتيلس_راوندينج_ERROR": "mizani.utils.ROUNDING_ERROR",
    "ميزاني_وتيلس_كونتينواوس_KINDS": "mizani.utils.CONTINUOUS_KINDS",
    "ميزاني_وتيلس_يبسيلون": "mizani.utils.EPSILON",
}

IMPORT_MODULES = ['mizani', 'mizani.bounds', 'mizani.breaks', 'mizani.labels', 'mizani.palettes', 'mizani.scale', 'mizani.transforms', 'mizani.typing', 'mizani.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mizani)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MIZANI_HELP = [
    "# mizani - مكتبة mizani للغة APL",
]

_MIZANI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mizani_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MIZANI_CONSTS:
        return MIZANI_CONSTS[word]
    if word in MIZANI_FUNCS:
        return MIZANI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MIZANI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MIZANI_TOKEN.sub(_mizani_replace, text)
