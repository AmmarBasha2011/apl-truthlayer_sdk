"""مولّد تلقائياً — مكتبة truthlayer_sdk لـ APL.

مكتبة truthlayer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية truthlayer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRUTHLAYER_SDK_FUNCS = {
    "تروثلير_تروث_لير": "truthlayer.TruthLayer",
    "تروثلير_تروث_لير_احذف_دوكومينت": "truthlayer.TruthLayer.delete_document",
    "تروثلير_تروث_لير_جلب_دوكومينت": "truthlayer.TruthLayer.get_document",
    "تروثلير_تروث_لير_خطأ": "truthlayer.TruthLayerError",
    "تروثلير_تروث_لير_فيريفي": "truthlayer.TruthLayer.verify",
    "تروثلير_تروث_لير_قائمة_دوكومينتس": "truthlayer.TruthLayer.list_documents",
    "تروثلير_تروث_لير_هيلث": "truthlayer.TruthLayer.health",
    "تروثلير_تروث_لير_وبلود_دوكومينت": "truthlayer.TruthLayer.upload_document",
    "تروثلير_فيريفيكاتيون_نتيجة": "truthlayer.VerificationResult",
    "تروثلير_كليم": "truthlayer.Claim",
}

TRUTHLAYER_SDK_CONSTS = {
}

IMPORT_MODULES = ['truthlayer']
IMPORT_CHECK = r"(?<![\w.])(?:truthlayer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRUTHLAYER_SDK_HELP = [
    "# truthlayer_sdk - مكتبة truthlayer للغة APL",
]

_TRUTHLAYER_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _truthlayer_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRUTHLAYER_SDK_CONSTS:
        return TRUTHLAYER_SDK_CONSTS[word]
    if word in TRUTHLAYER_SDK_FUNCS:
        return TRUTHLAYER_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRUTHLAYER_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRUTHLAYER_SDK_TOKEN.sub(_truthlayer_sdk_replace, text)
