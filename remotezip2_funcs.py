"""مولّد تلقائياً — مكتبة remotezip2 لـ APL.

مكتبة remotezip2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية remotezip2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REMOTEZIP2_FUNCS = {
    "ريموتيزيب_2_اوت_من_باوند": "remotezip2.OutOfBound",
    "ريموتيزيب_2_بارتيال_بوفير": "remotezip2.PartialBuffer",
    "ريموتيزيب_2_بارتيال_بوفير_أغلق": "remotezip2.PartialBuffer.close",
    "ريموتيزيب_2_بارتيال_بوفير_ابحث": "remotezip2.PartialBuffer.seek",
    "ريموتيزيب_2_بارتيال_بوفير_اقرأ": "remotezip2.PartialBuffer.read",
    "ريموتيزيب_2_بارتيال_بوفير_تيل": "remotezip2.PartialBuffer.tell",
    "ريموتيزيب_2_بيرويس": "remotezip2.pairwise",
    "ريموتيزيب_2_ريموت_IO": "remotezip2.RemoteIO",
    "ريموتيزيب_2_ريموت_IO_أغلق": "remotezip2.RemoteIO.close",
    "ريموتيزيب_2_ريموت_IO_ابحث": "remotezip2.RemoteIO.seek",
    "ريموتيزيب_2_ريموت_IO_اقرأ": "remotezip2.RemoteIO.read",
    "ريموتيزيب_2_ريموت_IO_تيل": "remotezip2.RemoteIO.tell",
    "ريموتيزيب_2_ريموت_IO_خطأ": "remotezip2.RemoteIOError",
    "ريموتيزيب_2_ريموت_IO_سيكابل": "remotezip2.RemoteIO.seekable",
    "ريموتيزيب_2_ريموت_IO_ضبط_بوسيتيون_إلى_حجم": "remotezip2.RemoteIO.set_position_to_size",
    "ريموتيزيب_2_ريموت_اضمم": "remotezip2.RemoteZip",
    "ريموتيزيب_2_ريموت_اضمم_حجم": "remotezip2.RemoteZip.size",
    "ريموتيزيب_2_ريموت_اضمم_خطأ": "remotezip2.RemoteZipError",
    "ريموتيزيب_2_ريموت_فيتشير": "remotezip2.RemoteFetcher",
    "ريموتيزيب_2_ريموت_فيتشير_بارس_مدى_هيدير": "remotezip2.RemoteFetcher.parse_range_header",
    "ريموتيزيب_2_ريموت_فيتشير_بريبار_ريكويست": "remotezip2.RemoteFetcher.prepare_request",
    "ريموتيزيب_2_ريموت_فيتشير_بويلد_مدى_هيدير": "remotezip2.RemoteFetcher.build_range_header",
    "ريموتيزيب_2_ريموت_فيتشير_جلب_ملف_حجم": "remotezip2.RemoteFetcher.get_file_size",
    "ريموتيزيب_2_ريموت_فيتشير_فيتش": "remotezip2.RemoteFetcher.fetch",
    "ريموتيزيب_2_مدى_نوت_سوبورتيد": "remotezip2.RangeNotSupported",
    "ريموتيزيب_2_مين": "remotezip2.main",
}

REMOTEZIP2_CONSTS = {
}

IMPORT_MODULES = ['remotezip2']
IMPORT_CHECK = r"(?<![\w.])(?:remotezip2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REMOTEZIP2_HELP = [
    "# remotezip2 - مكتبة remotezip2 للغة APL",
]

_REMOTEZIP2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _remotezip2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REMOTEZIP2_CONSTS:
        return REMOTEZIP2_CONSTS[word]
    if word in REMOTEZIP2_FUNCS:
        return REMOTEZIP2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REMOTEZIP2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REMOTEZIP2_TOKEN.sub(_remotezip2_replace, text)
