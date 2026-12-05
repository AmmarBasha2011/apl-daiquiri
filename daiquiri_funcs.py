"""مولّد تلقائياً — مكتبة daiquiri لـ APL.

مكتبة daiquiri للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية daiquiri، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DAIQUIRI_FUNCS = {
    "ديكويري_أنواع_TTY_ديتيكتيون_سجل_ريكورد": "daiquiri.types.TTYDetectionLogRecord",
    "ديكويري_أنواع_كولوريد_سجل_ريكورد": "daiquiri.types.ColoredLogRecord",
    "ديكويري_أنواع_يكستراس_سجل_ريكورد": "daiquiri.types.ExtrasLogRecord",
    "ديكويري_اوتبوت_اوتبوت": "daiquiri.output.Output",
    "ديكويري_اوتبوت_اوتبوت_أضف_إلى_لوجير": "daiquiri.output.Output.add_to_logger",
    "ديكويري_اوتبوت_تدفق": "daiquiri.output.Stream",
    "ديكويري_اوتبوت_تيميد_روتاتينج_ملف": "daiquiri.output.TimedRotatingFile",
    "ديكويري_اوتبوت_تيميد_روتاتينج_ملف_دو_رولوفير": "daiquiri.output.TimedRotatingFile.do_rollover",
    "ديكويري_اوتبوت_جاورنال": "daiquiri.output.Journal",
    "ديكويري_اوتبوت_جلب_بروجرام_اسم": "daiquiri.output.get_program_name",
    "ديكويري_اوتبوت_داتادوج": "daiquiri.output.Datadog",
    "ديكويري_اوتبوت_روتاتينج_ملف": "daiquiri.output.RotatingFile",
    "ديكويري_اوتبوت_روتاتينج_ملف_دو_رولوفير": "daiquiri.output.RotatingFile.do_rollover",
    "ديكويري_اوتبوت_سيسلوج": "daiquiri.output.Syslog",
    "ديكويري_اوتبوت_ملف": "daiquiri.output.File",
    "ديكويري_بارس_اند_ضبط_افتراضي_سجل_ليفيلس": "daiquiri.parse_and_set_default_log_levels",
    "ديكويري_جلب_لوجير": "daiquiri.getLogger",
    "ديكويري_سيتوب": "daiquiri.setup",
    "ديكويري_ضبط_افتراضي_سجل_ليفيلس": "daiquiri.set_default_log_levels",
    "ديكويري_فورماتير_داتادوج_فورماتير": "daiquiri.formatter.DatadogFormatter",
    "ديكويري_فورماتير_داتادوج_فورماتير_أضف_فيلدس": "daiquiri.formatter.DatadogFormatter.add_fields",
    "ديكويري_فورماتير_كولور_فورماتير": "daiquiri.formatter.ColorFormatter",
    "ديكويري_فورماتير_كولور_فورماتير_أضف_كولور": "daiquiri.formatter.ColorFormatter.add_color",
    "ديكويري_فورماتير_كولور_فورماتير_احذف_كولور": "daiquiri.formatter.ColorFormatter.remove_color",
    "ديكويري_فورماتير_كولور_فورماتير_فورمات": "daiquiri.formatter.ColorFormatter.format",
    "ديكويري_فورماتير_كولور_يكستراس_فورماتير": "daiquiri.formatter.ColorExtrasFormatter",
    "ديكويري_فورماتير_كولور_يكستراس_فورماتير_فورمات": "daiquiri.formatter.ColorExtrasFormatter.format",
    "ديكويري_فورماتير_يكستراس_فورماتير": "daiquiri.formatter.ExtrasFormatter",
    "ديكويري_فورماتير_يكستراس_فورماتير_أضف_يكستراس": "daiquiri.formatter.ExtrasFormatter.add_extras",
    "ديكويري_فورماتير_يكستراس_فورماتير_احذف_يكستراس": "daiquiri.formatter.ExtrasFormatter.remove_extras",
    "ديكويري_فورماتير_يكستراس_فورماتير_فورمات": "daiquiri.formatter.ExtrasFormatter.format",
    "ديكويري_كيورد_ارجومينت_ادابتير": "daiquiri.KeywordArgumentAdapter",
    "ديكويري_كيورد_ارجومينت_ادابتير_بروسيس": "daiquiri.KeywordArgumentAdapter.process",
    "ديكويري_هاندليرس_TTY_ديتيكتور_تدفق_هاندلير": "daiquiri.handlers.TTYDetectorStreamHandler",
    "ديكويري_هاندليرس_TTY_ديتيكتور_تدفق_هاندلير_فورمات": "daiquiri.handlers.TTYDetectorStreamHandler.format",
    "ديكويري_هاندليرس_بلين_نص_داتاجرام_هاندلير": "daiquiri.handlers.PlainTextDatagramHandler",
    "ديكويري_هاندليرس_بلين_نص_داتاجرام_هاندلير_ماك_بيكل": "daiquiri.handlers.PlainTextDatagramHandler.makePickle",
    "ديكويري_هاندليرس_بلين_نص_سوكيت_هاندلير": "daiquiri.handlers.PlainTextSocketHandler",
    "ديكويري_هاندليرس_بلين_نص_سوكيت_هاندلير_ماك_بيكل": "daiquiri.handlers.PlainTextSocketHandler.makePickle",
    "ديكويري_هاندليرس_جاورنال_هاندلير": "daiquiri.handlers.JournalHandler",
    "ديكويري_هاندليرس_جاورنال_هاندلير_يميت": "daiquiri.handlers.JournalHandler.emit",
    "ديكويري_هاندليرس_سيسلوج_هاندلير": "daiquiri.handlers.SyslogHandler",
    "ديكويري_هاندليرس_سيسلوج_هاندلير_يميت": "daiquiri.handlers.SyslogHandler.emit",
}

DAIQUIRI_CONSTS = {
    "ديكويري_فورماتير_افتراضي_فورمات": "daiquiri.formatter.DEFAULT_FORMAT",
    "ديكويري_فورماتير_افتراضي_يكستراس_فورمات": "daiquiri.formatter.DEFAULT_EXTRAS_FORMAT",
    "ديكويري_فورماتير_كولور_فورماتير_COLOR_STOP": "daiquiri.formatter.ColorFormatter.COLOR_STOP",
}

IMPORT_MODULES = ['daiquiri', 'daiquiri.formatter', 'daiquiri.handlers', 'daiquiri.output', 'daiquiri.types']
IMPORT_CHECK = r"(?<![\w.])(?:daiquiri)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DAIQUIRI_HELP = [
    "# daiquiri - مكتبة daiquiri للغة APL",
]

_DAIQUIRI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _daiquiri_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DAIQUIRI_CONSTS:
        return DAIQUIRI_CONSTS[word]
    if word in DAIQUIRI_FUNCS:
        return DAIQUIRI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DAIQUIRI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DAIQUIRI_TOKEN.sub(_daiquiri_replace, text)
