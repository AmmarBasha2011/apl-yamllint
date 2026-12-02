"""مولّد تلقائياً — مكتبة yamllint لـ APL.

فحص ملفات YAML.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yamllint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAMLLINT_FUNCS = {
    "يامل_لينت_إعداد_جلب_يكستينديد_إعداد_ملف": "yamllint.config.get_extended_config_file",
    "يامل_لينت_إعداد_فاليدات_رول_كونف": "yamllint.config.validate_rule_conf",
    "يامل_لينت_إعداد_يامل_لينت_إعداد": "yamllint.config.YamlLintConfig",
    "يامل_لينت_إعداد_يامل_لينت_إعداد_بارس": "yamllint.config.YamlLintConfig.parse",
    "يامل_لينت_إعداد_يامل_لينت_إعداد_خطأ": "yamllint.config.YamlLintConfigError",
    "يامل_لينت_إعداد_يامل_لينت_إعداد_فاليدات": "yamllint.config.YamlLintConfig.validate",
    "يامل_لينت_إعداد_يامل_لينت_إعداد_مدّد": "yamllint.config.YamlLintConfig.extend",
    "يامل_لينت_إعداد_يامل_لينت_إعداد_يس_ملف_يجنوريد": "yamllint.config.YamlLintConfig.is_file_ignored",
    "يامل_لينت_إعداد_يامل_لينت_إعداد_يس_يامل_ملف": "yamllint.config.YamlLintConfig.is_yaml_file",
    "يامل_لينت_إعداد_يامل_لينت_إعداد_ينابليد_روليس": "yamllint.config.YamlLintConfig.enabled_rules",
    "يامل_لينت_بارسير_توكين": "yamllint.parser.Token",
    "يامل_لينت_بارسير_توكين_ور_كومينت_جينيراتور": "yamllint.parser.token_or_comment_generator",
    "يامل_لينت_بارسير_توكين_ور_كومينت_ور_سطر_جينيراتور": "yamllint.parser.token_or_comment_or_line_generator",
    "يامل_لينت_بارسير_سطر": "yamllint.parser.Line",
    "يامل_لينت_بارسير_سطر_جينيراتور": "yamllint.parser.line_generator",
    "يامل_لينت_بارسير_كومينت": "yamllint.parser.Comment",
    "يامل_لينت_بارسير_كومينت_يس_ينلين": "yamllint.parser.Comment.is_inline",
    "يامل_لينت_بارسير_كومينتس_بيتوين_توكينس": "yamllint.parser.comments_between_tokens",
    "يامل_لينت_ديكودير_أسطر_ين_فيليس": "yamllint.decoder.lines_in_files",
    "يامل_لينت_ديكودير_اوتو_ديكود": "yamllint.decoder.auto_decode",
    "يامل_لينت_ديكودير_ديتيكت_ينكودينج": "yamllint.decoder.detect_encoding",
    "يامل_لينت_روليس_انتشورس_تشيك": "yamllint.rules.anchors.check",
    "يامل_لينت_روليس_براسيس_تشيك": "yamllint.rules.braces.check",
    "يامل_لينت_روليس_براكيتس_تشيك": "yamllint.rules.brackets.check",
    "يامل_لينت_روليس_تروثي_تشيك": "yamllint.rules.truthy.check",
    "يامل_لينت_روليس_تروثي_يامل_سبيك_فيرسيون_فور_دوكومينت": "yamllint.rules.truthy.yaml_spec_version_for_document",
    "يامل_لينت_روليس_تريلينج_سباسيس_تشيك": "yamllint.rules.trailing_spaces.check",
    "يامل_لينت_روليس_جديد_أسطر_تشيك": "yamllint.rules.new_lines.check",
    "يامل_لينت_روليس_جديد_سطر_عند_نهاية_من_ملف_تشيك": "yamllint.rules.new_line_at_end_of_file.check",
    "يامل_لينت_روليس_جلب": "yamllint.rules.get",
    "يامل_لينت_روليس_دوكومينت_بدء_تشيك": "yamllint.rules.document_start.check",
    "يامل_لينت_روليس_دوكومينت_نهاية_تشيك": "yamllint.rules.document_end.check",
    "يامل_لينت_روليس_سطر_طول_تشيك": "yamllint.rules.line_length.check",
    "يامل_لينت_روليس_سطر_طول_تشيك_ينلين_مابينج": "yamllint.rules.line_length.check_inline_mapping",
    "يامل_لينت_روليس_عشري_قيم_تشيك": "yamllint.rules.float_values.check",
    "يامل_لينت_روليس_كوتيد_سترينجس_تشيك": "yamllint.rules.quoted_strings.check",
    "يامل_لينت_روليس_كوتيد_سترينجس_فاليدات": "yamllint.rules.quoted_strings.VALIDATE",
    "يامل_لينت_روليس_كولونس_تشيك": "yamllint.rules.colons.check",
    "يامل_لينت_روليس_كوماس_تشيك": "yamllint.rules.commas.check",
    "يامل_لينت_روليس_كومون_جلب_ريل_نهاية_سطر": "yamllint.rules.common.get_real_end_line",
    "يامل_لينت_روليس_كومون_جلب_سطر_يندينت": "yamllint.rules.common.get_line_indent",
    "يامل_لينت_روليس_كومون_سباسيس_بعد": "yamllint.rules.common.spaces_after",
    "يامل_لينت_روليس_كومون_سباسيس_قبل": "yamllint.rules.common.spaces_before",
    "يامل_لينت_روليس_كومون_يس_يكسبليسيت_مفتاح": "yamllint.rules.common.is_explicit_key",
    "يامل_لينت_روليس_كومينتس_تشيك": "yamllint.rules.comments.check",
    "يامل_لينت_روليس_كومينتس_يندينتاتيون_تشيك": "yamllint.rules.comments_indentation.check",
    "يامل_لينت_روليس_مفتاح_دوبليكاتيس_بارينت": "yamllint.rules.key_duplicates.Parent",
    "يامل_لينت_روليس_مفتاح_دوبليكاتيس_تشيك": "yamllint.rules.key_duplicates.check",
    "يامل_لينت_روليس_مفتاح_ورديرينج_بارينت": "yamllint.rules.key_ordering.Parent",
    "يامل_لينت_روليس_مفتاح_ورديرينج_تشيك": "yamllint.rules.key_ordering.check",
    "يامل_لينت_روليس_هيفينس_تشيك": "yamllint.rules.hyphens.check",
    "يامل_لينت_روليس_وكتال_قيم_تشيك": "yamllint.rules.octal_values.check",
    "يامل_لينت_روليس_يمبتي_أسطر_تشيك": "yamllint.rules.empty_lines.check",
    "يامل_لينت_روليس_يمبتي_قيم_تشيك": "yamllint.rules.empty_values.check",
    "يامل_لينت_روليس_يندينتاتيون_بارينت": "yamllint.rules.indentation.Parent",
    "يامل_لينت_روليس_يندينتاتيون_تشيك": "yamllint.rules.indentation.check",
    "يامل_لينت_روليس_يندينتاتيون_تشيك_سكالار_يندينتاتيون": "yamllint.rules.indentation.check_scalar_indentation",
    "يامل_لينت_كلي_جد_بروجيكت_إعداد_فيليباث": "yamllint.cli.find_project_config_filepath",
    "يامل_لينت_كلي_جد_فيليس_ريكورسيفيلي": "yamllint.cli.find_files_recursively",
    "يامل_لينت_كلي_سوبورتس_كولور": "yamllint.cli.supports_color",
    "يامل_لينت_كلي_شغّل": "yamllint.cli.run",
    "يامل_لينت_كلي_شو_بروبليمس": "yamllint.cli.show_problems",
    "يامل_لينت_كلي_فورمات": "yamllint.cli.Format",
    "يامل_لينت_كلي_فورمات_بارسابل": "yamllint.cli.Format.parsable",
    "يامل_لينت_كلي_فورمات_جيثوب": "yamllint.cli.Format.github",
    "يامل_لينت_كلي_فورمات_ستاندارد": "yamllint.cli.Format.standard",
    "يامل_لينت_كلي_فورمات_ستاندارد_كولور": "yamllint.cli.Format.standard_color",
    "يامل_لينت_لينتير_جلب_سينتاكس_خطأ": "yamllint.linter.get_syntax_error",
    "يامل_لينت_لينتير_جلب_كوسميتيك_بروبليمس": "yamllint.linter.get_cosmetic_problems",
    "يامل_لينت_لينتير_شغّل": "yamllint.linter.run",
    "يامل_لينت_لينتير_لينت_بروبليم": "yamllint.linter.LintProblem",
}

YAMLLINT_CONSTS = {
    "يامل_لينت_APP_NAME": "yamllint.APP_NAME",
    "يامل_لينت_APP_ديسكريبتيون": "yamllint.APP_DESCRIPTION",
    "يامل_لينت_APP_فيرسيون": "yamllint.APP_VERSION",
    "يامل_لينت_روليس_انتشورس_ID": "yamllint.rules.anchors.ID",
    "يامل_لينت_روليس_انتشورس_TYPE": "yamllint.rules.anchors.TYPE",
    "يامل_لينت_روليس_براسيس_ID": "yamllint.rules.braces.ID",
    "يامل_لينت_روليس_براسيس_TYPE": "yamllint.rules.braces.TYPE",
    "يامل_لينت_روليس_براكيتس_ID": "yamllint.rules.brackets.ID",
    "يامل_لينت_روليس_براكيتس_TYPE": "yamllint.rules.brackets.TYPE",
    "يامل_لينت_روليس_تروثي_ID": "yamllint.rules.truthy.ID",
    "يامل_لينت_روليس_تروثي_TYPE": "yamllint.rules.truthy.TYPE",
    "يامل_لينت_روليس_تريلينج_سباسيس_ID": "yamllint.rules.trailing_spaces.ID",
    "يامل_لينت_روليس_تريلينج_سباسيس_TYPE": "yamllint.rules.trailing_spaces.TYPE",
    "يامل_لينت_روليس_جديد_أسطر_ID": "yamllint.rules.new_lines.ID",
    "يامل_لينت_روليس_جديد_أسطر_TYPE": "yamllint.rules.new_lines.TYPE",
    "يامل_لينت_روليس_جديد_سطر_عند_نهاية_من_ملف_ID": "yamllint.rules.new_line_at_end_of_file.ID",
    "يامل_لينت_روليس_جديد_سطر_عند_نهاية_من_ملف_TYPE": "yamllint.rules.new_line_at_end_of_file.TYPE",
    "يامل_لينت_روليس_دوكومينت_بدء_ID": "yamllint.rules.document_start.ID",
    "يامل_لينت_روليس_دوكومينت_بدء_TYPE": "yamllint.rules.document_start.TYPE",
    "يامل_لينت_روليس_دوكومينت_نهاية_ID": "yamllint.rules.document_end.ID",
    "يامل_لينت_روليس_دوكومينت_نهاية_TYPE": "yamllint.rules.document_end.TYPE",
    "يامل_لينت_روليس_سطر_طول_ID": "yamllint.rules.line_length.ID",
    "يامل_لينت_روليس_سطر_طول_TYPE": "yamllint.rules.line_length.TYPE",
    "يامل_لينت_روليس_عشري_قيم_ID": "yamllint.rules.float_values.ID",
    "يامل_لينت_روليس_عشري_قيم_TYPE": "yamllint.rules.float_values.TYPE",
    "يامل_لينت_روليس_كوتيد_سترينجس_ID": "yamllint.rules.quoted_strings.ID",
    "يامل_لينت_روليس_كوتيد_سترينجس_TYPE": "yamllint.rules.quoted_strings.TYPE",
    "يامل_لينت_روليس_كوتيد_سترينجس_افتراضي_سكالار_TAG": "yamllint.rules.quoted_strings.DEFAULT_SCALAR_TAG",
    "يامل_لينت_روليس_كولونس_ID": "yamllint.rules.colons.ID",
    "يامل_لينت_روليس_كولونس_TYPE": "yamllint.rules.colons.TYPE",
    "يامل_لينت_روليس_كوماس_ID": "yamllint.rules.commas.ID",
    "يامل_لينت_روليس_كوماس_TYPE": "yamllint.rules.commas.TYPE",
    "يامل_لينت_روليس_كومينتس_ID": "yamllint.rules.comments.ID",
    "يامل_لينت_روليس_كومينتس_TYPE": "yamllint.rules.comments.TYPE",
    "يامل_لينت_روليس_كومينتس_يندينتاتيون_ID": "yamllint.rules.comments_indentation.ID",
    "يامل_لينت_روليس_كومينتس_يندينتاتيون_TYPE": "yamllint.rules.comments_indentation.TYPE",
    "يامل_لينت_روليس_مفتاح_دوبليكاتيس_ID": "yamllint.rules.key_duplicates.ID",
    "يامل_لينت_روليس_مفتاح_دوبليكاتيس_MAP": "yamllint.rules.key_duplicates.MAP",
    "يامل_لينت_روليس_مفتاح_دوبليكاتيس_SEQ": "yamllint.rules.key_duplicates.SEQ",
    "يامل_لينت_روليس_مفتاح_دوبليكاتيس_TYPE": "yamllint.rules.key_duplicates.TYPE",
    "يامل_لينت_روليس_مفتاح_ورديرينج_ID": "yamllint.rules.key_ordering.ID",
    "يامل_لينت_روليس_مفتاح_ورديرينج_MAP": "yamllint.rules.key_ordering.MAP",
    "يامل_لينت_روليس_مفتاح_ورديرينج_SEQ": "yamllint.rules.key_ordering.SEQ",
    "يامل_لينت_روليس_مفتاح_ورديرينج_TYPE": "yamllint.rules.key_ordering.TYPE",
    "يامل_لينت_روليس_هيفينس_ID": "yamllint.rules.hyphens.ID",
    "يامل_لينت_روليس_هيفينس_TYPE": "yamllint.rules.hyphens.TYPE",
    "يامل_لينت_روليس_وكتال_قيم_ID": "yamllint.rules.octal_values.ID",
    "يامل_لينت_روليس_وكتال_قيم_TYPE": "yamllint.rules.octal_values.TYPE",
    "يامل_لينت_روليس_يمبتي_أسطر_ID": "yamllint.rules.empty_lines.ID",
    "يامل_لينت_روليس_يمبتي_أسطر_TYPE": "yamllint.rules.empty_lines.TYPE",
    "يامل_لينت_روليس_يمبتي_قيم_ID": "yamllint.rules.empty_values.ID",
    "يامل_لينت_روليس_يمبتي_قيم_TYPE": "yamllint.rules.empty_values.TYPE",
    "يامل_لينت_روليس_يندينتاتيون_B_ENT": "yamllint.rules.indentation.B_ENT",
    "يامل_لينت_روليس_يندينتاتيون_B_MAP": "yamllint.rules.indentation.B_MAP",
    "يامل_لينت_روليس_يندينتاتيون_B_SEQ": "yamllint.rules.indentation.B_SEQ",
    "يامل_لينت_روليس_يندينتاتيون_F_MAP": "yamllint.rules.indentation.F_MAP",
    "يامل_لينت_روليس_يندينتاتيون_F_SEQ": "yamllint.rules.indentation.F_SEQ",
    "يامل_لينت_روليس_يندينتاتيون_ID": "yamllint.rules.indentation.ID",
    "يامل_لينت_روليس_يندينتاتيون_KEY": "yamllint.rules.indentation.KEY",
    "يامل_لينت_روليس_يندينتاتيون_ROOT": "yamllint.rules.indentation.ROOT",
    "يامل_لينت_روليس_يندينتاتيون_TYPE": "yamllint.rules.indentation.TYPE",
    "يامل_لينت_روليس_يندينتاتيون_VAL": "yamllint.rules.indentation.VAL",
    "يامل_لينت_كلي_APP_NAME": "yamllint.cli.APP_NAME",
    "يامل_لينت_كلي_APP_ديسكريبتيون": "yamllint.cli.APP_DESCRIPTION",
    "يامل_لينت_كلي_APP_فيرسيون": "yamllint.cli.APP_VERSION",
}

IMPORT_MODULES = ['yamllint', 'yamllint.cli', 'yamllint.config', 'yamllint.decoder', 'yamllint.linter', 'yamllint.parser', 'yamllint.rules', 'yamllint.rules.anchors', 'yamllint.rules.braces', 'yamllint.rules.brackets', 'yamllint.rules.colons', 'yamllint.rules.commas', 'yamllint.rules.comments', 'yamllint.rules.comments_indentation', 'yamllint.rules.common', 'yamllint.rules.document_end', 'yamllint.rules.document_start', 'yamllint.rules.empty_lines', 'yamllint.rules.empty_values', 'yamllint.rules.float_values', 'yamllint.rules.hyphens', 'yamllint.rules.indentation', 'yamllint.rules.key_duplicates', 'yamllint.rules.key_ordering', 'yamllint.rules.line_length', 'yamllint.rules.new_line_at_end_of_file', 'yamllint.rules.new_lines', 'yamllint.rules.octal_values', 'yamllint.rules.quoted_strings', 'yamllint.rules.trailing_spaces', 'yamllint.rules.truthy']
IMPORT_CHECK = r"(?<![\w.])(?:yamllint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAMLLINT_HELP = [
    "# yamllint - فحص ملفات YAML",
]

_YAMLLINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yamllint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAMLLINT_CONSTS:
        return YAMLLINT_CONSTS[word]
    if word in YAMLLINT_FUNCS:
        return YAMLLINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAMLLINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAMLLINT_TOKEN.sub(_yamllint_replace, text)
