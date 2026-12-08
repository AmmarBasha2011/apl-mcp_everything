"""مولّد تلقائياً — مكتبة mcp_everything لـ APL.

مكتبة mcp_everything للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_everything، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_EVERYTHING_FUNCS = {
    "مكب_يفيريثينج_إعداد_بويلد_سيرفير_ينتري": "mcp_everything.config.build_server_entry",
    "مكب_يفيريثينج_إعداد_بيثون_يكسيكوتابل": "mcp_everything.config.python_executable",
    "مكب_يفيريثينج_إعداد_جلب_كلاود_إعداد_مسار": "mcp_everything.config.get_claude_config_path",
    "مكب_يفيريثينج_إعداد_حمّل_إعداد": "mcp_everything.config.load_config",
    "مكب_يفيريثينج_إعداد_ساف_إعداد": "mcp_everything.config.save_config",
    "مكب_يفيريثينج_سيرف_داشبورد_هاندلير": "mcp_everything.serve.DashboardHandler",
    "مكب_يفيريثينج_سيرف_داشبورد_هاندلير_دو_GET": "mcp_everything.serve.DashboardHandler.do_GET",
    "مكب_يفيريثينج_سيرف_داشبورد_هاندلير_دو_POST": "mcp_everything.serve.DashboardHandler.do_POST",
    "مكب_يفيريثينج_سيرف_داشبورد_هاندلير_دو_خيارات": "mcp_everything.serve.DashboardHandler.do_OPTIONS",
    "مكب_يفيريثينج_سيرف_داشبورد_هاندلير_سجل_ميساج": "mcp_everything.serve.DashboardHandler.log_message",
    "مكب_يفيريثينج_سيرف_شغّل_سيرفير": "mcp_everything.serve.run_server",
    "مكب_يفيريثينج_سيرفير_تيستس_شغّل_تيست": "mcp_everything.server_tests.run_test",
    "مكب_يفيريثينج_ينف_وتيلس_اقرأ_ينف_مفاتيح": "mcp_everything.env_utils.read_env_keys",
    "مكب_يفيريثينج_ينف_وتيلس_اكتب_ينف_مفتاح": "mcp_everything.env_utils.write_env_key",
    "مكب_يفيريثينج_ينف_وتيلس_جلب_ينف_ملف_مسار": "mcp_everything.env_utils.get_env_file_path",
    "مكب_يفيريثينج_ينف_وتيلس_حمّل_مكب_ينف": "mcp_everything.env_utils.load_mcp_env",
}

MCP_EVERYTHING_CONSTS = {
    "مكب_يفيريثينج_سيرف_PORT": "mcp_everything.serve.PORT",
    "مكب_يفيريثينج_سيرف_داشبورد_HTML": "mcp_everything.serve.DASHBOARD_HTML",
    "مكب_يفيريثينج_سيرفير_تيمبلات_تيمبلات": "mcp_everything.server_template.TEMPLATE",
    "مكب_يفيريثينج_كلي_بانير": "mcp_everything.cli.BANNER",
}

IMPORT_MODULES = ['mcp_everything', 'mcp_everything.cli', 'mcp_everything.config', 'mcp_everything.env_utils', 'mcp_everything.serve', 'mcp_everything.server_template', 'mcp_everything.server_tests']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_everything)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_EVERYTHING_HELP = [
    "# mcp_everything - مكتبة mcp_everything للغة APL",
]

_MCP_EVERYTHING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_everything_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_EVERYTHING_CONSTS:
        return MCP_EVERYTHING_CONSTS[word]
    if word in MCP_EVERYTHING_FUNCS:
        return MCP_EVERYTHING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_EVERYTHING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_EVERYTHING_TOKEN.sub(_mcp_everything_replace, text)
