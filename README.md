Last updated: 2026-12-05

# مكتبة daiquiri للغة APL

مكتبة daiquiri للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `daiquiri`.

## التثبيت

```
عمار مكتبة تحميل daiquiri
```

أو من داخل مشروعك:

```apl
استورد daiquiri
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `daiquiri`، فلازم تكون متسطبة:

```
pip install daiquiri
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 43، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديكويري_أنواع_TTY_ديتيكتيون_سجل_ريكورد` | `daiquiri.types.TTYDetectionLogRecord` | دالة |
| `ديكويري_أنواع_كولوريد_سجل_ريكورد` | `daiquiri.types.ColoredLogRecord` | دالة |
| `ديكويري_أنواع_يكستراس_سجل_ريكورد` | `daiquiri.types.ExtrasLogRecord` | دالة |
| `ديكويري_اوتبوت_اوتبوت` | `daiquiri.output.Output` | دالة |
| `ديكويري_اوتبوت_اوتبوت_أضف_إلى_لوجير` | `daiquiri.output.Output.add_to_logger` | دالة |
| `ديكويري_اوتبوت_تدفق` | `daiquiri.output.Stream` | دالة |
| `ديكويري_اوتبوت_تيميد_روتاتينج_ملف` | `daiquiri.output.TimedRotatingFile` | دالة |
| `ديكويري_اوتبوت_تيميد_روتاتينج_ملف_دو_رولوفير` | `daiquiri.output.TimedRotatingFile.do_rollover` | دالة |
| `ديكويري_اوتبوت_جاورنال` | `daiquiri.output.Journal` | دالة |
| `ديكويري_اوتبوت_جلب_بروجرام_اسم` | `daiquiri.output.get_program_name` | دالة |
| `ديكويري_اوتبوت_داتادوج` | `daiquiri.output.Datadog` | دالة |
| `ديكويري_اوتبوت_روتاتينج_ملف` | `daiquiri.output.RotatingFile` | دالة |
| `ديكويري_اوتبوت_روتاتينج_ملف_دو_رولوفير` | `daiquiri.output.RotatingFile.do_rollover` | دالة |
| `ديكويري_اوتبوت_سيسلوج` | `daiquiri.output.Syslog` | دالة |
| `ديكويري_اوتبوت_ملف` | `daiquiri.output.File` | دالة |
| `ديكويري_بارس_اند_ضبط_افتراضي_سجل_ليفيلس` | `daiquiri.parse_and_set_default_log_levels` | دالة |
| `ديكويري_جلب_لوجير` | `daiquiri.getLogger` | دالة |
| `ديكويري_سيتوب` | `daiquiri.setup` | دالة |
| `ديكويري_ضبط_افتراضي_سجل_ليفيلس` | `daiquiri.set_default_log_levels` | دالة |
| `ديكويري_فورماتير_داتادوج_فورماتير` | `daiquiri.formatter.DatadogFormatter` | دالة |
| `ديكويري_فورماتير_داتادوج_فورماتير_أضف_فيلدس` | `daiquiri.formatter.DatadogFormatter.add_fields` | دالة |
| `ديكويري_فورماتير_كولور_فورماتير` | `daiquiri.formatter.ColorFormatter` | دالة |
| `ديكويري_فورماتير_كولور_فورماتير_أضف_كولور` | `daiquiri.formatter.ColorFormatter.add_color` | دالة |
| `ديكويري_فورماتير_كولور_فورماتير_احذف_كولور` | `daiquiri.formatter.ColorFormatter.remove_color` | دالة |
| `ديكويري_فورماتير_كولور_فورماتير_فورمات` | `daiquiri.formatter.ColorFormatter.format` | دالة |
| `ديكويري_فورماتير_كولور_يكستراس_فورماتير` | `daiquiri.formatter.ColorExtrasFormatter` | دالة |
| `ديكويري_فورماتير_كولور_يكستراس_فورماتير_فورمات` | `daiquiri.formatter.ColorExtrasFormatter.format` | دالة |
| `ديكويري_فورماتير_يكستراس_فورماتير` | `daiquiri.formatter.ExtrasFormatter` | دالة |
| `ديكويري_فورماتير_يكستراس_فورماتير_أضف_يكستراس` | `daiquiri.formatter.ExtrasFormatter.add_extras` | دالة |
| `ديكويري_فورماتير_يكستراس_فورماتير_احذف_يكستراس` | `daiquiri.formatter.ExtrasFormatter.remove_extras` | دالة |
| `ديكويري_فورماتير_يكستراس_فورماتير_فورمات` | `daiquiri.formatter.ExtrasFormatter.format` | دالة |
| `ديكويري_كيورد_ارجومينت_ادابتير` | `daiquiri.KeywordArgumentAdapter` | دالة |
| `ديكويري_كيورد_ارجومينت_ادابتير_بروسيس` | `daiquiri.KeywordArgumentAdapter.process` | دالة |
| `ديكويري_هاندليرس_TTY_ديتيكتور_تدفق_هاندلير` | `daiquiri.handlers.TTYDetectorStreamHandler` | دالة |
| `ديكويري_هاندليرس_TTY_ديتيكتور_تدفق_هاندلير_فورمات` | `daiquiri.handlers.TTYDetectorStreamHandler.format` | دالة |
| `ديكويري_هاندليرس_بلين_نص_داتاجرام_هاندلير` | `daiquiri.handlers.PlainTextDatagramHandler` | دالة |
| `ديكويري_هاندليرس_بلين_نص_داتاجرام_هاندلير_ماك_بيكل` | `daiquiri.handlers.PlainTextDatagramHandler.makePickle` | دالة |
| `ديكويري_هاندليرس_بلين_نص_سوكيت_هاندلير` | `daiquiri.handlers.PlainTextSocketHandler` | دالة |
| `ديكويري_هاندليرس_بلين_نص_سوكيت_هاندلير_ماك_بيكل` | `daiquiri.handlers.PlainTextSocketHandler.makePickle` | دالة |
| `ديكويري_هاندليرس_جاورنال_هاندلير` | `daiquiri.handlers.JournalHandler` | دالة |
| `ديكويري_هاندليرس_جاورنال_هاندلير_يميت` | `daiquiri.handlers.JournalHandler.emit` | دالة |
| `ديكويري_هاندليرس_سيسلوج_هاندلير` | `daiquiri.handlers.SyslogHandler` | دالة |
| `ديكويري_هاندليرس_سيسلوج_هاندلير_يميت` | `daiquiri.handlers.SyslogHandler.emit` | دالة |
| `ديكويري_فورماتير_افتراضي_فورمات` | `daiquiri.formatter.DEFAULT_FORMAT` | ثابت |
| `ديكويري_فورماتير_افتراضي_يكستراس_فورمات` | `daiquiri.formatter.DEFAULT_EXTRAS_FORMAT` | ثابت |
| `ديكويري_فورماتير_كولور_فورماتير_COLOR_STOP` | `daiquiri.formatter.ColorFormatter.COLOR_STOP` | ثابت |
