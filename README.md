# مكتبة mizani للغة APL

مكتبة mizani للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mizani`.

## التثبيت

```
عمار مكتبة تحميل mizani
```

أو من داخل مشروعك:

```apl
استورد mizani
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mizani`، فلازم تكون متسطبة:

```
pip install mizani
```

## الكلمات اللي بتضيفها

**165 عنصراً عربياً** (الدوال: 147، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميزاني_باليتيس_ابس_اري` | `mizani.palettes.abs_area` | دالة |
| `ميزاني_باليتيس_اري_بال` | `mizani.palettes.area_pal` | دالة |
| `ميزاني_باليتيس_بريوير_بال` | `mizani.palettes.brewer_pal` | دالة |
| `ميزاني_باليتيس_جرادينت_ن_بال` | `mizani.palettes.gradient_n_pal` | دالة |
| `ميزاني_باليتيس_جري_بال` | `mizani.palettes.grey_pal` | دالة |
| `ميزاني_باليتيس_ديساتورات_بال` | `mizani.palettes.desaturate_pal` | دالة |
| `ميزاني_باليتيس_ريسكال_بال` | `mizani.palettes.rescale_pal` | دالة |
| `ميزاني_باليتيس_كريون_باليت` | `mizani.palettes.crayon_palette` | دالة |
| `ميزاني_باليتيس_كسكد_باليت` | `mizani.palettes.xkcd_palette` | دالة |
| `ميزاني_باليتيس_كماب_بال` | `mizani.palettes.cmap_pal` | دالة |
| `ميزاني_باليتيس_كماب_د_بال` | `mizani.palettes.cmap_d_pal` | دالة |
| `ميزاني_باليتيس_كوبيهيليكس_بال` | `mizani.palettes.cubehelix_pal` | دالة |
| `ميزاني_باليتيس_لاشيء_بال` | `mizani.palettes.none_pal` | دالة |
| `ميزاني_باليتيس_مانوال_بال` | `mizani.palettes.manual_pal` | دالة |
| `ميزاني_باليتيس_هسلوف_باليت` | `mizani.palettes.hsluv_palette` | دالة |
| `ميزاني_باليتيس_هلس_بال` | `mizani.palettes.hls_pal` | دالة |
| `ميزاني_باليتيس_هلس_باليت` | `mizani.palettes.hls_palette` | دالة |
| `ميزاني_باليتيس_هوي_بال` | `mizani.palettes.hue_pal` | دالة |
| `ميزاني_باليتيس_يدينتيتي_بال` | `mizani.palettes.identity_pal` | دالة |
| `ميزاني_باوندس_ريسكال` | `mizani.bounds.rescale` | دالة |
| `ميزاني_باوندس_ريسكال_أقصى` | `mizani.bounds.rescale_max` | دالة |
| `ميزاني_باوندس_ريسكال_ميد` | `mizani.bounds.rescale_mid` | دالة |
| `ميزاني_باوندس_زيرو_مدى` | `mizani.bounds.zero_range` | دالة |
| `ميزاني_باوندس_سكويش` | `mizani.bounds.squish` | دالة |
| `ميزاني_باوندس_سكويش_ينفينيت` | `mizani.bounds.squish_infinite` | دالة |
| `ميزاني_باوندس_سينسور` | `mizani.bounds.censor` | دالة |
| `ميزاني_باوندس_يكسباند_مدى` | `mizani.bounds.expand_range` | دالة |
| `ميزاني_باوندس_يكسباند_مدى_مميز` | `mizani.bounds.expand_range_distinct` | دالة |
| `ميزاني_بريكس_بريكس_تاريخ` | `mizani.breaks.breaks_date` | دالة |
| `ميزاني_بريكس_بريكس_تاريخ_ويدث` | `mizani.breaks.breaks_date_width` | دالة |
| `ميزاني_بريكس_بريكس_سجل` | `mizani.breaks.breaks_log` | دالة |
| `ميزاني_بريكس_بريكس_سيملوج` | `mizani.breaks.breaks_symlog` | دالة |
| `ميزاني_بريكس_بريكس_فرق_زمني` | `mizani.breaks.breaks_timedelta` | دالة |
| `ميزاني_بريكس_بريكس_فرق_زمني_ويدث` | `mizani.breaks.breaks_timedelta_width` | دالة |
| `ميزاني_بريكس_بريكس_ويدث` | `mizani.breaks.breaks_width` | دالة |
| `ميزاني_بريكس_بريكس_يكستينديد` | `mizani.breaks.breaks_extended` | دالة |
| `ميزاني_بريكس_بريكس_يكستينديد_دينسيتي` | `mizani.breaks.breaks_extended.density` | دالة |
| `ميزاني_بريكس_بريكس_يكستينديد_دينسيتي_أقصى` | `mizani.breaks.breaks_extended.density_max` | دالة |
| `ميزاني_بريكس_بريكس_يكستينديد_سيمبليسيتي` | `mizani.breaks.breaks_extended.simplicity` | دالة |
| `ميزاني_بريكس_بريكس_يكستينديد_سيمبليسيتي_أقصى` | `mizani.breaks.breaks_extended.simplicity_max` | دالة |
| `ميزاني_بريكس_بريكس_يكستينديد_كوفيراج` | `mizani.breaks.breaks_extended.coverage` | دالة |
| `ميزاني_بريكس_بريكس_يكستينديد_كوفيراج_أقصى` | `mizani.breaks.breaks_extended.coverage_max` | دالة |
| `ميزاني_بريكس_بريكس_يكستينديد_ليجيبيليتي` | `mizani.breaks.breaks_extended.legibility` | دالة |
| `ميزاني_بريكس_مينور_بريكس` | `mizani.breaks.minor_breaks` | دالة |
| `ميزاني_بريكس_مينور_بريكس_ترانس` | `mizani.breaks.minor_breaks_trans` | دالة |
| `ميزاني_ترانسفورمس_اتانه_ترانس` | `mizani.transforms.atanh_trans` | دالة |
| `ميزاني_ترانسفورمس_اتانه_ترانس_ترانسفورم` | `mizani.transforms.atanh_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_اتانه_ترانس_ينفيرس` | `mizani.transforms.atanh_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_اسن_ترانس` | `mizani.transforms.asn_trans` | دالة |
| `ميزاني_ترانسفورمس_اسن_ترانس_ترانسفورم` | `mizani.transforms.asn_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_اسن_ترانس_ينفيرس` | `mizani.transforms.asn_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_اعكس_ترانس` | `mizani.transforms.reverse_trans` | دالة |
| `ميزاني_ترانسفورمس_اعكس_ترانس_ترانسفورم` | `mizani.transforms.reverse_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_اعكس_ترانس_ينفيرس` | `mizani.transforms.reverse_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_بد_فرق_زمني_ترانس` | `mizani.transforms.pd_timedelta_trans` | دالة |
| `ميزاني_ترانسفورمس_بروبابيليتي_ترانس` | `mizani.transforms.probability_trans` | دالة |
| `ميزاني_ترانسفورمس_بروبابيليتي_ترانس_ترانسفورم` | `mizani.transforms.probability_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_بروبابيليتي_ترانس_ينفيرس` | `mizani.transforms.probability_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_بروبيت_ترانس` | `mizani.transforms.probit_trans` | دالة |
| `ميزاني_ترانسفورمس_بسيودو_سجل_ترانس` | `mizani.transforms.pseudo_log_trans` | دالة |
| `ميزاني_ترانسفورمس_بسيودو_سجل_ترانس_ترانسفورم` | `mizani.transforms.pseudo_log_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_بسيودو_سجل_ترانس_مينور_بريكس` | `mizani.transforms.pseudo_log_trans.minor_breaks` | دالة |
| `ميزاني_ترانسفورمس_بسيودو_سجل_ترانس_ينفيرس` | `mizani.transforms.pseudo_log_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_بوكسكوكس_ترانس` | `mizani.transforms.boxcox_trans` | دالة |
| `ميزاني_ترانسفورمس_بوكسكوكس_ترانس_ترانسفورم` | `mizani.transforms.boxcox_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_بوكسكوكس_ترانس_ينفيرس` | `mizani.transforms.boxcox_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_تاريخ_ووقت_ترانس` | `mizani.transforms.datetime_trans` | دالة |
| `ميزاني_ترانسفورمس_تاريخ_ووقت_ترانس_ترانسفورم` | `mizani.transforms.datetime_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_تاريخ_ووقت_ترانس_ديف_نوع_إلى_نوم` | `mizani.transforms.datetime_trans.diff_type_to_num` | دالة |
| `ميزاني_ترانسفورمس_تاريخ_ووقت_ترانس_ينفيرس` | `mizani.transforms.datetime_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_ترانس` | `mizani.transforms.trans` | دالة |
| `ميزاني_ترانسفورمس_ترانس_بريكس` | `mizani.transforms.trans.breaks` | دالة |
| `ميزاني_ترانسفورمس_ترانس_ترانسفورم` | `mizani.transforms.trans.transform` | دالة |
| `ميزاني_ترانسفورمس_ترانس_جديد` | `mizani.transforms.trans_new` | دالة |
| `ميزاني_ترانسفورمس_ترانس_ديف_نوع_إلى_نوم` | `mizani.transforms.trans.diff_type_to_num` | دالة |
| `ميزاني_ترانسفورمس_ترانس_فورمات` | `mizani.transforms.trans.format` | دالة |
| `ميزاني_ترانسفورمس_ترانس_مينور_بريكس` | `mizani.transforms.trans.minor_breaks` | دالة |
| `ميزاني_ترانسفورمس_ترانس_ينفيرس` | `mizani.transforms.trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_جيترانس` | `mizani.transforms.gettrans` | دالة |
| `ميزاني_ترانسفورمس_ريسيبروكال_ترانس` | `mizani.transforms.reciprocal_trans` | دالة |
| `ميزاني_ترانسفورمس_ريسيبروكال_ترانس_ترانسفورم` | `mizani.transforms.reciprocal_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_ريسيبروكال_ترانس_ينفيرس` | `mizani.transforms.reciprocal_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_سجل_10_ترانس` | `mizani.transforms.log10_trans` | دالة |
| `ميزاني_ترانسفورمس_سجل_1_ب_ترانس` | `mizani.transforms.log1p_trans` | دالة |
| `ميزاني_ترانسفورمس_سجل_1_ب_ترانس_ترانسفورم` | `mizani.transforms.log1p_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_سجل_1_ب_ترانس_ينفيرس` | `mizani.transforms.log1p_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_سجل_2_ترانس` | `mizani.transforms.log2_trans` | دالة |
| `ميزاني_ترانسفورمس_سجل_ترانس` | `mizani.transforms.log_trans` | دالة |
| `ميزاني_ترانسفورمس_سجل_ترانس_ترانسفورم` | `mizani.transforms.log_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_سجل_ترانس_ينفيرس` | `mizani.transforms.log_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_سقرت_ترانس` | `mizani.transforms.sqrt_trans` | دالة |
| `ميزاني_ترانسفورمس_سقرت_ترانس_ترانسفورم` | `mizani.transforms.sqrt_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_سقرت_ترانس_ينفيرس` | `mizani.transforms.sqrt_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_سيملوج_ترانس` | `mizani.transforms.symlog_trans` | دالة |
| `ميزاني_ترانسفورمس_سيملوج_ترانس_ترانسفورم` | `mizani.transforms.symlog_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_سيملوج_ترانس_ينفيرس` | `mizani.transforms.symlog_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_فرق_زمني_ترانس` | `mizani.transforms.timedelta_trans` | دالة |
| `ميزاني_ترانسفورمس_فرق_زمني_ترانس_ترانسفورم` | `mizani.transforms.timedelta_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_فرق_زمني_ترانس_ديف_نوع_إلى_نوم` | `mizani.transforms.timedelta_trans.diff_type_to_num` | دالة |
| `ميزاني_ترانسفورمس_فرق_زمني_ترانس_ينفيرس` | `mizani.transforms.timedelta_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_لوجيت_ترانس` | `mizani.transforms.logit_trans` | دالة |
| `ميزاني_ترانسفورمس_مودولوس_ترانس` | `mizani.transforms.modulus_trans` | دالة |
| `ميزاني_ترانسفورمس_مودولوس_ترانس_ترانسفورم` | `mizani.transforms.modulus_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_مودولوس_ترانس_ينفيرس` | `mizani.transforms.modulus_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_يدينتيتي_ترانس` | `mizani.transforms.identity_trans` | دالة |
| `ميزاني_ترانسفورمس_يدينتيتي_ترانس_ترانسفورم` | `mizani.transforms.identity_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_يدينتيتي_ترانس_ينفيرس` | `mizani.transforms.identity_trans.inverse` | دالة |
| `ميزاني_ترانسفورمس_يكسب_ترانس` | `mizani.transforms.exp_trans` | دالة |
| `ميزاني_ترانسفورمس_يكسب_ترانس_ترانسفورم` | `mizani.transforms.exp_trans.transform` | دالة |
| `ميزاني_ترانسفورمس_يكسب_ترانس_ينفيرس` | `mizani.transforms.exp_trans.inverse` | دالة |
| `ميزاني_سكال_سكال_ديسكريت` | `mizani.scale.scale_discrete` | دالة |
| `ميزاني_سكال_سكال_ديسكريت_ابلي` | `mizani.scale.scale_discrete.apply` | دالة |
| `ميزاني_سكال_سكال_ديسكريت_ترين` | `mizani.scale.scale_discrete.train` | دالة |
| `ميزاني_سكال_سكال_ديسكريت_طبّق` | `mizani.scale.scale_discrete.map` | دالة |
| `ميزاني_سكال_سكال_كونتينواوس` | `mizani.scale.scale_continuous` | دالة |
| `ميزاني_سكال_سكال_كونتينواوس_ابلي` | `mizani.scale.scale_continuous.apply` | دالة |
| `ميزاني_سكال_سكال_كونتينواوس_ترين` | `mizani.scale.scale_continuous.train` | دالة |
| `ميزاني_سكال_سكال_كونتينواوس_طبّق` | `mizani.scale.scale_continuous.map` | دالة |
| `ميزاني_لابيلس_ترتيبي` | `mizani.labels.ordinal` | دالة |
| `ميزاني_لابيلس_لابيل_بايتات` | `mizani.labels.label_bytes` | دالة |
| `ميزاني_لابيلس_لابيل_بفالوي` | `mizani.labels.label_pvalue` | دالة |
| `ميزاني_لابيلس_لابيل_بيرسينت` | `mizani.labels.label_percent` | دالة |
| `ميزاني_لابيلس_لابيل_تاريخ` | `mizani.labels.label_date` | دالة |
| `ميزاني_لابيلس_لابيل_ترتيبي` | `mizani.labels.label_ordinal` | دالة |
| `ميزاني_لابيلس_لابيل_رقم` | `mizani.labels.label_number` | دالة |
| `ميزاني_لابيلس_لابيل_سجل` | `mizani.labels.label_log` | دالة |
| `ميزاني_لابيلس_لابيل_علمي` | `mizani.labels.label_scientific` | دالة |
| `ميزاني_لابيلس_لابيل_فاصلة` | `mizani.labels.label_comma` | دالة |
| `ميزاني_لابيلس_لابيل_فرق_زمني` | `mizani.labels.label_timedelta` | دالة |
| `ميزاني_لابيلس_لابيل_كورينسي` | `mizani.labels.label_currency` | دالة |
| `ميزاني_لابيلس_لابيل_كوستوم` | `mizani.labels.label_custom` | دالة |
| `ميزاني_وتيلس_أدنى_أقصى` | `mizani.utils.min_max` | دالة |
| `ميزاني_وتيلس_بريسيسيون` | `mizani.utils.precision` | دالة |
| `ميزاني_وتيلس_تريم_بريكس` | `mizani.utils.trim_breaks` | دالة |
| `ميزاني_وتيلس_جلب_تيميزون` | `mizani.utils.get_timezone` | دالة |
| `ميزاني_وتيلس_جلب_كاتيجوريس` | `mizani.utils.get_categories` | دالة |
| `ميزاني_وتيلس_جلب_كومون_ينتيرفال` | `mizani.utils.get_common_interval` | دالة |
| `ميزاني_وتيلس_جلب_نول_قيمة` | `mizani.utils.get_null_value` | دالة |
| `ميزاني_وتيلس_راوند_أي` | `mizani.utils.round_any` | دالة |
| `ميزاني_وتيلس_سام_سجل_10_وردير_من_ماجنيتود` | `mizani.utils.same_log10_order_of_magnitude` | دالة |
| `ميزاني_وتيلس_سجل` | `mizani.utils.log` | دالة |
| `ميزاني_وتيلس_طابق` | `mizani.utils.match` | دالة |
| `ميزاني_وتيلس_فوروارد_فيل` | `mizani.utils.forward_fill` | دالة |
| `ميزاني_وتيلس_هل_فيكتور` | `mizani.utils.is_vector` | دالة |
| `ميزاني_وتيلس_يدينتيتي` | `mizani.utils.identity` | دالة |
| `ميزاني_وتيلس_يملك_دتيب` | `mizani.utils.has_dtype` | دالة |
| `ميزاني_وتيلس_ين_ليميتس` | `mizani.utils.in_limits` | دالة |
| `ميزاني_باليتيس_TYPE_تشيكينج` | `mizani.palettes.TYPE_CHECKING` | ثابت |
| `ميزاني_باوندس_TYPE_تشيكينج` | `mizani.bounds.TYPE_CHECKING` | ثابت |
| `ميزاني_باوندس_يبسيلون` | `mizani.bounds.EPSILON` | ثابت |
| `ميزاني_بريكس_TYPE_تشيكينج` | `mizani.breaks.TYPE_CHECKING` | ثابت |
| `ميزاني_ترانسفورمس_TYPE_تشيكينج` | `mizani.transforms.TYPE_CHECKING` | ثابت |
| `ميزاني_ترانسفورمس_ماكسير` | `mizani.transforms.MAXYEAR` | ثابت |
| `ميزاني_ترانسفورمس_مينير` | `mizani.transforms.MINYEAR` | ثابت |
| `ميزاني_تيبينج_TYPE_تشيكينج` | `mizani.typing.TYPE_CHECKING` | ثابت |
| `ميزاني_سكال_TYPE_تشيكينج` | `mizani.scale.TYPE_CHECKING` | ثابت |
| `ميزاني_سكال_ديسكريت_KINDS` | `mizani.scale.DISCRETE_KINDS` | ثابت |
| `ميزاني_سكال_كونتينواوس_KINDS` | `mizani.scale.CONTINUOUS_KINDS` | ثابت |
| `ميزاني_لابيلس_TYPE_تشيكينج` | `mizani.labels.TYPE_CHECKING` | ثابت |
| `ميزاني_وتيلس_ABS_TOL` | `mizani.utils.ABS_TOL` | ثابت |
| `ميزاني_وتيلس_TYPE_تشيكينج` | `mizani.utils.TYPE_CHECKING` | ثابت |
| `ميزاني_وتيلس_ديسكريت_KINDS` | `mizani.utils.DISCRETE_KINDS` | ثابت |
| `ميزاني_وتيلس_راوندينج_ERROR` | `mizani.utils.ROUNDING_ERROR` | ثابت |
| `ميزاني_وتيلس_كونتينواوس_KINDS` | `mizani.utils.CONTINUOUS_KINDS` | ثابت |
| `ميزاني_وتيلس_يبسيلون` | `mizani.utils.EPSILON` | ثابت |
