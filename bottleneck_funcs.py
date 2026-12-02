"""مولّد تلقائياً — مكتبة bottleneck لـ APL.

دوال NumPy السريعة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bottleneck، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOTTLENECK_FUNCS = {
    "اختناق_بينتشمارك_اوتوتيميت_اوتوتيميت": "bottleneck.benchmark.autotimeit.autotimeit",
    "اختناق_بينتشمارك_اوتوتيميت_اوتوسكالير": "bottleneck.benchmark.autotimeit.autoscaler",
    "اختناق_بينتشمارك_بينتش_بينتش": "bottleneck.benchmark.bench.bench",
    "اختناق_بينتشمارك_بينتش_بينتشسويت": "bottleneck.benchmark.bench.benchsuite",
    "اختناق_بينتشمارك_بينتش_تيمير": "bottleneck.benchmark.bench.timer",
    "اختناق_بينتشمارك_بينتش_جيتاري": "bottleneck.benchmark.bench.getarray",
    "اختناق_بينتشمارك_بينتش_ديتيليد_بينتش_ديتيليد": "bottleneck.benchmark.bench_detailed.bench_detailed",
    "اختناق_بينتشمارك_بينتش_ديتيليد_بينتشسويت": "bottleneck.benchmark.bench_detailed.benchsuite",
    "اختناق_بينتشمارك_بينتش_ديتيليد_تيمير": "bottleneck.benchmark.bench_detailed.timer",
    "اختناق_بينتشمارك_بينتش_ديتيليد_جلب_ينستروكتيونس": "bottleneck.benchmark.bench_detailed.get_instructions",
    "اختناق_ريدوك_النان": "bottleneck.reduce.allnan",
    "اختناق_ريدوك_انينان": "bottleneck.reduce.anynan",
    "اختناق_ريدوك_س": "bottleneck.reduce.ss",
    "اختناق_ريدوك_نانارجماكس": "bottleneck.reduce.nanargmax",
    "اختناق_ريدوك_نانارجمين": "bottleneck.reduce.nanargmin",
    "اختناق_ريدوك_نانستد": "bottleneck.reduce.nanstd",
    "اختناق_ريدوك_نانسوم": "bottleneck.reduce.nansum",
    "اختناق_ريدوك_نانفار": "bottleneck.reduce.nanvar",
    "اختناق_ريدوك_نانماكس": "bottleneck.reduce.nanmax",
    "اختناق_ريدوك_نانميديان": "bottleneck.reduce.nanmedian",
    "اختناق_ريدوك_نانمين": "bottleneck.reduce.nanmean",
    "اختناق_ريدوك_نانمين_2": "bottleneck.reduce.nanmin",
    "اختناق_ريدوك_وسيط": "bottleneck.reduce.median",
    "اختناق_سرك_بن_إعداد_إنشاء_إعداد_ه": "bottleneck.src.bn_config.create_config_h",
    "اختناق_سرك_بن_إعداد_تشيك_جك_فونكتيون_اتريبوت": "bottleneck.src.bn_config.check_gcc_function_attribute",
    "اختناق_سرك_بن_إعداد_تشيك_ينلين": "bottleneck.src.bn_config.check_inline",
    "اختناق_سرك_بن_إعداد_يس_جك": "bottleneck.src.bn_config.is_gcc",
    "اختناق_سرك_بن_إعداد_يس_كلانج": "bottleneck.src.bn_config.is_clang",
    "اختناق_سرك_بن_تيمبلات_أول_وكورينك": "bottleneck.src.bn_template.first_occurence",
    "اختناق_سرك_بن_تيمبلات_التالي_بلوك": "bottleneck.src.bn_template.next_block",
    "اختناق_سرك_بن_تيمبلات_تيمبلات": "bottleneck.src.bn_template.template",
    "اختناق_سرك_بن_تيمبلات_دتيب_تيمبلاتينج": "bottleneck.src.bn_template.dtype_templating",
    "اختناق_سرك_بن_تيمبلات_دتيب_معلومات": "bottleneck.src.bn_template.dtype_info",
    "اختناق_سرك_بن_تيمبلات_كرر_تيمبلاتينج": "bottleneck.src.bn_template.repeat_templating",
    "اختناق_سرك_بن_تيمبلات_كرر_معلومات": "bottleneck.src.bn_template.repeat_info",
    "اختناق_سرك_بن_تيمبلات_كوت_نص": "bottleneck.src.bn_template.quote_string",
    "اختناق_سرك_بن_تيمبلات_ماك_ك_فيليس": "bottleneck.src.bn_template.make_c_files",
    "اختناق_سرك_بن_تيمبلات_نص_تيمبلاتينج": "bottleneck.src.bn_template.string_templating",
    "اختناق_سرك_بن_تيمبلات_يكسباند_دتيبيس": "bottleneck.src.bn_template.expand_dtypes",
    "اختناق_سرك_بن_تيمبلات_يكسباند_فونكتيونس_دتيب": "bottleneck.src.bn_template.expand_functions_dtype",
    "اختناق_سرك_بن_تيمبلات_يكسباند_فونكتيونس_كرر": "bottleneck.src.bn_template.expand_functions_repeat",
    "اختناق_سرك_بن_تيمبلات_يكسباند_كرر": "bottleneck.src.bn_template.expand_repeat",
    "اختناق_سلو_ريدوك_النان": "bottleneck.slow.reduce.allnan",
    "اختناق_سلو_ريدوك_انينان": "bottleneck.slow.reduce.anynan",
    "اختناق_سلو_ريدوك_س": "bottleneck.slow.reduce.ss",
    "اختناق_سلو_ريدوك_نانارجماكس": "bottleneck.slow.reduce.nanargmax",
    "اختناق_سلو_ريدوك_نانارجمين": "bottleneck.slow.reduce.nanargmin",
    "اختناق_سلو_ريدوك_نانستد": "bottleneck.slow.reduce.nanstd",
    "اختناق_سلو_ريدوك_نانفار": "bottleneck.slow.reduce.nanvar",
    "اختناق_سلو_ريدوك_نانماكس": "bottleneck.slow.reduce.nanmax",
    "اختناق_سلو_ريدوك_نانميديان": "bottleneck.slow.reduce.nanmedian",
    "اختناق_سلو_ريدوك_نانمين": "bottleneck.slow.reduce.nanmin",
    "اختناق_سلو_ريدوك_وسيط": "bottleneck.slow.reduce.median",
    "اختناق_سلو_موف_لاسترانك": "bottleneck.slow.move.lastrank",
    "اختناق_سلو_موف_موف_أدنى": "bottleneck.slow.move.move_min",
    "اختناق_سلو_موف_موف_أقصى": "bottleneck.slow.move.move_max",
    "اختناق_سلو_موف_موف_ارجماكس": "bottleneck.slow.move.move_argmax",
    "اختناق_سلو_موف_موف_ارجمين": "bottleneck.slow.move.move_argmin",
    "اختناق_سلو_موف_موف_رانك": "bottleneck.slow.move.move_rank",
    "اختناق_سلو_موف_موف_ستد": "bottleneck.slow.move.move_std",
    "اختناق_سلو_موف_موف_فار": "bottleneck.slow.move.move_var",
    "اختناق_سلو_موف_موف_فونك": "bottleneck.slow.move.move_func",
    "اختناق_سلو_موف_موف_متوسط": "bottleneck.slow.move.move_mean",
    "اختناق_سلو_موف_موف_مجموع": "bottleneck.slow.move.move_sum",
    "اختناق_سلو_موف_موف_وسيط": "bottleneck.slow.move.move_median",
    "اختناق_سلو_نونريدوك_اكسيس_بوش": "bottleneck.slow.nonreduce_axis.push",
    "اختناق_سلو_نونريدوك_اكسيس_رانكداتا": "bottleneck.slow.nonreduce_axis.rankdata",
    "اختناق_سلو_نونريدوك_اكسيس_سيبي_رانكداتا": "bottleneck.slow.nonreduce_axis.scipy_rankdata",
    "اختناق_سلو_نونريدوك_اكسيس_نانرانكداتا": "bottleneck.slow.nonreduce_axis.nanrankdata",
    "اختناق_سلو_نونريدوك_ريبلاك": "bottleneck.slow.nonreduce.replace",
    "اختناق_موف_موف_أدنى": "bottleneck.move.move_min",
    "اختناق_موف_موف_أقصى": "bottleneck.move.move_max",
    "اختناق_موف_موف_ارجماكس": "bottleneck.move.move_argmax",
    "اختناق_موف_موف_ارجمين": "bottleneck.move.move_argmin",
    "اختناق_موف_موف_رانك": "bottleneck.move.move_rank",
    "اختناق_موف_موف_ستد": "bottleneck.move.move_std",
    "اختناق_موف_موف_فار": "bottleneck.move.move_var",
    "اختناق_موف_موف_متوسط": "bottleneck.move.move_mean",
    "اختناق_موف_موف_مجموع": "bottleneck.move.move_sum",
    "اختناق_موف_موف_وسيط": "bottleneck.move.move_median",
    "اختناق_نونريدوك_اكسيس_ارجبارتيتيون": "bottleneck.nonreduce_axis.argpartition",
    "اختناق_نونريدوك_اكسيس_بوش": "bottleneck.nonreduce_axis.push",
    "اختناق_نونريدوك_اكسيس_رانكداتا": "bottleneck.nonreduce_axis.rankdata",
    "اختناق_نونريدوك_اكسيس_قسّم": "bottleneck.nonreduce_axis.partition",
    "اختناق_نونريدوك_اكسيس_نانرانكداتا": "bottleneck.nonreduce_axis.nanrankdata",
    "اختناق_نونريدوك_ريبلاك": "bottleneck.nonreduce.replace",
}

BOTTLENECK_CONSTS = {
}

IMPORT_MODULES = ['bottleneck', 'bottleneck.benchmark.autotimeit', 'bottleneck.benchmark.bench', 'bottleneck.benchmark.bench_detailed', 'bottleneck.move', 'bottleneck.nonreduce', 'bottleneck.nonreduce_axis', 'bottleneck.reduce', 'bottleneck.slow.move', 'bottleneck.slow.nonreduce', 'bottleneck.slow.nonreduce_axis', 'bottleneck.slow.reduce', 'bottleneck.src.bn_config', 'bottleneck.src.bn_template']
IMPORT_CHECK = r"(?<![\w.])(?:bottleneck)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOTTLENECK_HELP = [
    "# bottleneck - دوال NumPy السريعة",
]

_BOTTLENECK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bottleneck_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOTTLENECK_CONSTS:
        return BOTTLENECK_CONSTS[word]
    if word in BOTTLENECK_FUNCS:
        return BOTTLENECK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOTTLENECK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOTTLENECK_TOKEN.sub(_bottleneck_replace, text)
