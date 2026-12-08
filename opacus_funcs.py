"""مولّد تلقائياً — مكتبة opacus لـ APL.

مكتبة benchmarks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية benchmarks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPACUS_FUNCS = {
    "بينتشماركس_بينتشمارك_لير_شغّل_لير_بينتشمارك": "benchmarks.benchmark_layer.run_layer_benchmark",
    "بينتشماركس_بينتشمارك_لير_مين": "benchmarks.benchmark_layer.main",
    "بينتشماركس_شغّل_بينتشماركس_شغّل_اند_ساف_بينتشمارك": "benchmarks.run_benchmarks.run_and_save_benchmark",
    "بينتشماركس_شغّل_بينتشماركس_مين": "benchmarks.run_benchmarks.main",
    "بينتشماركس_ليرس_LSTM_أساس": "benchmarks.layers.LSTMBase",
    "بينتشماركس_ليرس_LSTM_أساس_فوروارد_فقط": "benchmarks.layers.LSTMBase.forward_only",
    "بينتشماركس_ليرس_MHA_أساس": "benchmarks.layers.MHABase",
    "بينتشماركس_ليرس_MHA_أساس_فوروارد_فقط": "benchmarks.layers.MHABase.forward_only",
    "بينتشماركس_ليرس_RNN_أساس": "benchmarks.layers.RNNBase",
    "بينتشماركس_ليرس_RNN_أساس_فوروارد_فقط": "benchmarks.layers.RNNBase.forward_only",
    "بينتشماركس_ليرس_جمّع_نورم_أساس": "benchmarks.layers.GroupNormBase",
    "بينتشماركس_ليرس_كونف_أساس": "benchmarks.layers.ConvBase",
    "بينتشماركس_ليرس_لير": "benchmarks.layers.Layer",
    "بينتشماركس_ليرس_لير_إلى": "benchmarks.layers.Layer.to",
    "بينتشماركس_ليرس_لير_فاكتوري": "benchmarks.layers.LayerFactory",
    "بينتشماركس_ليرس_لير_فاكتوري_إنشاء": "benchmarks.layers.LayerFactory.create",
    "بينتشماركس_ليرس_لير_فوروارد_باكوارد": "benchmarks.layers.Layer.forward_backward",
    "بينتشماركس_ليرس_لير_فوروارد_فقط": "benchmarks.layers.Layer.forward_only",
    "بينتشماركس_ليرس_لير_ماك_بريفات": "benchmarks.layers.Layer.make_private",
    "بينتشماركس_ليرس_لير_نورم_أساس": "benchmarks.layers.LayerNormBase",
    "بينتشماركس_ليرس_لير_نوع": "benchmarks.layers.LayerType",
    "بينتشماركس_ليرس_لينير_أساس": "benchmarks.layers.LinearBase",
    "بينتشماركس_ليرس_يمبيدينج_أساس": "benchmarks.layers.EmbeddingBase",
    "بينتشماركس_ليرس_ينستانك_نورم_أساس": "benchmarks.layers.InstanceNormBase",
    "بينتشماركس_وتيلس_جلب_لير_ضبط": "benchmarks.utils.get_layer_set",
    "بينتشماركس_وتيلس_جلب_مسار": "benchmarks.utils.get_path",
    "بينتشماركس_وتيلس_جينيرات_ريبورت": "benchmarks.utils.generate_report",
    "بينتشماركس_وتيلس_ريسيت_بيك_ميموري_إحصاءات": "benchmarks.utils.reset_peak_memory_stats",
    "بينتشماركس_وتيلس_ساف_ريسولتس": "benchmarks.utils.save_results",
    "بينتشماركس_وتيلس_ميموري": "benchmarks.utils.Memory",
}

OPACUS_CONSTS = {
    "بينتشماركس_ليرس_لير_نوع_CONV": "benchmarks.layers.LayerType.CONV",
    "بينتشماركس_ليرس_لير_نوع_DPGRU": "benchmarks.layers.LayerType.DPGRU",
    "بينتشماركس_ليرس_لير_نوع_DPMHA": "benchmarks.layers.LayerType.DPMHA",
    "بينتشماركس_ليرس_لير_نوع_DPRNN": "benchmarks.layers.LayerType.DPRNN",
    "بينتشماركس_ليرس_لير_نوع_GRU": "benchmarks.layers.LayerType.GRU",
    "بينتشماركس_ليرس_لير_نوع_LSTM": "benchmarks.layers.LayerType.LSTM",
    "بينتشماركس_ليرس_لير_نوع_MHA": "benchmarks.layers.LayerType.MHA",
    "بينتشماركس_ليرس_لير_نوع_RNN": "benchmarks.layers.LayerType.RNN",
    "بينتشماركس_ليرس_لير_نوع_جراوبنورم": "benchmarks.layers.LayerType.GROUPNORM",
    "بينتشماركس_ليرس_لير_نوع_دبلستم": "benchmarks.layers.LayerType.DPLSTM",
    "بينتشماركس_ليرس_لير_نوع_ليرنورم": "benchmarks.layers.LayerType.LAYERNORM",
    "بينتشماركس_ليرس_لير_نوع_لينير": "benchmarks.layers.LayerType.LINEAR",
    "بينتشماركس_ليرس_لير_نوع_يمبيدينج": "benchmarks.layers.LayerType.EMBEDDING",
    "بينتشماركس_ليرس_لير_نوع_ينستانسينورم": "benchmarks.layers.LayerType.INSTANCENORM",
}

IMPORT_MODULES = ['benchmarks', 'benchmarks.benchmark_layer', 'benchmarks.layers', 'benchmarks.run_benchmarks', 'benchmarks.utils']
IMPORT_CHECK = r"(?<![\w.])(?:benchmarks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPACUS_HELP = [
    "# opacus - مكتبة benchmarks للغة APL",
]

_OPACUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opacus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPACUS_CONSTS:
        return OPACUS_CONSTS[word]
    if word in OPACUS_FUNCS:
        return OPACUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPACUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPACUS_TOKEN.sub(_opacus_replace, text)
