"""مولّد تلقائياً — مكتبة arxiv_tool_analyzer لـ APL.

مكتبة arxiv_tool_analyzer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arxiv_tool_analyzer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARXIV_TOOL_ANALYZER_FUNCS = {
    "اركسيف_تول_اناليزير_اركسيف_سيرتش_ساف_إلى_يكسيل": "arxiv_tool_analyzer.arxiv_search.save_to_excel",
    "اركسيف_تول_اناليزير_اركسيف_سيرتش_فيتش_اركسيف_بيانات": "arxiv_tool_analyzer.arxiv_search.fetch_arxiv_data",
    "اركسيف_تول_اناليزير_سيرتش_تيرمس_جد_ماتشينج_سينتينسيس": "arxiv_tool_analyzer.search_terms.find_matching_sentences",
    "اركسيف_تول_اناليزير_سيرتش_تيرمس_سيرتش_تيرمس_ين_ابستراكتس": "arxiv_tool_analyzer.search_terms.search_terms_in_abstracts",
    "اركسيف_تول_اناليزير_ميرج_فيليس_ميرج_يكسيل_فيليس": "arxiv_tool_analyzer.merge_files.merge_excel_files",
}

ARXIV_TOOL_ANALYZER_CONSTS = {
}

IMPORT_MODULES = ['arxiv_tool_analyzer', 'arxiv_tool_analyzer.arxiv_search', 'arxiv_tool_analyzer.merge_files', 'arxiv_tool_analyzer.search_terms']
IMPORT_CHECK = r"(?<![\w.])(?:arxiv_tool_analyzer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARXIV_TOOL_ANALYZER_HELP = [
    "# arxiv_tool_analyzer - مكتبة arxiv_tool_analyzer للغة APL",
]

_ARXIV_TOOL_ANALYZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arxiv_tool_analyzer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARXIV_TOOL_ANALYZER_CONSTS:
        return ARXIV_TOOL_ANALYZER_CONSTS[word]
    if word in ARXIV_TOOL_ANALYZER_FUNCS:
        return ARXIV_TOOL_ANALYZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARXIV_TOOL_ANALYZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARXIV_TOOL_ANALYZER_TOKEN.sub(_arxiv_tool_analyzer_replace, text)
