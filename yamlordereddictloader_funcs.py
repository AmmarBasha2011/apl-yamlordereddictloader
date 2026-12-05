"""مولّد تلقائياً — مكتبة yamlordereddictloader لـ APL.

مكتبة yamlordereddictloader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yamlordereddictloader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAMLORDEREDDICTLOADER_FUNCS = {
    "ياملورديريديكتلودير_دومبير": "yamlordereddictloader.Dumper",
    "ياملورديريديكتلودير_دومبير_ريبريسينت_ورديريديكت": "yamlordereddictloader.Dumper.represent_ordereddict",
    "ياملورديريديكتلودير_ريبريسينت_ورديريديكت": "yamlordereddictloader.represent_ordereddict",
    "ياملورديريديكتلودير_ساف_دومبير": "yamlordereddictloader.SafeDumper",
    "ياملورديريديكتلودير_ساف_دومبير_ريبريسينت_ورديريديكت": "yamlordereddictloader.SafeDumper.represent_ordereddict",
    "ياملورديريديكتلودير_ساف_لودير": "yamlordereddictloader.SafeLoader",
    "ياملورديريديكتلودير_ساف_لودير_كونستروكت_مابينج": "yamlordereddictloader.SafeLoader.construct_mapping",
    "ياملورديريديكتلودير_ساف_لودير_كونستروكت_يامل_طبّق": "yamlordereddictloader.SafeLoader.construct_yaml_map",
    "ياملورديريديكتلودير_كونستروكت_مابينج": "yamlordereddictloader.construct_mapping",
    "ياملورديريديكتلودير_كونستروكت_يامل_طبّق": "yamlordereddictloader.construct_yaml_map",
    "ياملورديريديكتلودير_لودير": "yamlordereddictloader.Loader",
    "ياملورديريديكتلودير_لودير_كونستروكت_مابينج": "yamlordereddictloader.Loader.construct_mapping",
    "ياملورديريديكتلودير_لودير_كونستروكت_يامل_طبّق": "yamlordereddictloader.Loader.construct_yaml_map",
}

YAMLORDEREDDICTLOADER_CONSTS = {
}

IMPORT_MODULES = ['yamlordereddictloader']
IMPORT_CHECK = r"(?<![\w.])(?:yamlordereddictloader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAMLORDEREDDICTLOADER_HELP = [
    "# yamlordereddictloader - مكتبة yamlordereddictloader للغة APL",
]

_YAMLORDEREDDICTLOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yamlordereddictloader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAMLORDEREDDICTLOADER_CONSTS:
        return YAMLORDEREDDICTLOADER_CONSTS[word]
    if word in YAMLORDEREDDICTLOADER_FUNCS:
        return YAMLORDEREDDICTLOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAMLORDEREDDICTLOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAMLORDEREDDICTLOADER_TOKEN.sub(_yamlordereddictloader_replace, text)
