"""مولّد تلقائياً — مكتبة mpv_yt لـ APL.

مكتبة mpv_yt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mpv_yt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MPV_YT_FUNCS = {
    "مبف_يت_كلي_جلب_تدفق_سيليكتيون": "mpv_yt.cli.get_stream_selection",
    "مبف_يت_كلي_جلب_مبف_يكسيكوتابل_مسار": "mpv_yt.cli.get_mpv_executable_path",
    "مبف_يت_كلي_شغّل": "mpv_yt.cli.run",
    "مبف_يت_كلي_لاونتش_مبف": "mpv_yt.cli.launch_mpv",
    "مبف_يت_كلي_مين": "mpv_yt.cli.main",
    "مبف_يت_ياوتوب_بارسير_بارس_ستريمس": "mpv_yt.youtube_parser.parse_streams",
    "مبف_يت_ياوتوب_جلب_بلير_بيانات": "mpv_yt.youtube.get_player_data",
    "مبف_يت_ياوتوب_ياو_توب_ابي_خطأ": "mpv_yt.youtube.YouTubeApiError",
}

MPV_YT_CONSTS = {
}

IMPORT_MODULES = ['mpv_yt', 'mpv_yt.cli', 'mpv_yt.youtube', 'mpv_yt.youtube_parser']
IMPORT_CHECK = r"(?<![\w.])(?:mpv_yt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MPV_YT_HELP = [
    "# mpv_yt - مكتبة mpv_yt للغة APL",
]

_MPV_YT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mpv_yt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MPV_YT_CONSTS:
        return MPV_YT_CONSTS[word]
    if word in MPV_YT_FUNCS:
        return MPV_YT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MPV_YT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MPV_YT_TOKEN.sub(_mpv_yt_replace, text)
