Last updated: 2026-12-02

# مكتبة yamllint للغة APL

فحص ملفات YAML. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yamllint`.

## التثبيت

```
عمار مكتبة تحميل yamllint
```

أو من داخل مشروعك:

```apl
استورد yamllint
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yamllint`، فلازم تكون متسطبة:

```
pip install yamllint
```

## الكلمات اللي بتضيفها

**136 عنصراً عربياً** (الدوال: 71، الثوابت: 65).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يامل_لينت_إعداد_جلب_يكستينديد_إعداد_ملف` | `yamllint.config.get_extended_config_file` | دالة |
| `يامل_لينت_إعداد_فاليدات_رول_كونف` | `yamllint.config.validate_rule_conf` | دالة |
| `يامل_لينت_إعداد_يامل_لينت_إعداد` | `yamllint.config.YamlLintConfig` | دالة |
| `يامل_لينت_إعداد_يامل_لينت_إعداد_بارس` | `yamllint.config.YamlLintConfig.parse` | دالة |
| `يامل_لينت_إعداد_يامل_لينت_إعداد_خطأ` | `yamllint.config.YamlLintConfigError` | دالة |
| `يامل_لينت_إعداد_يامل_لينت_إعداد_فاليدات` | `yamllint.config.YamlLintConfig.validate` | دالة |
| `يامل_لينت_إعداد_يامل_لينت_إعداد_مدّد` | `yamllint.config.YamlLintConfig.extend` | دالة |
| `يامل_لينت_إعداد_يامل_لينت_إعداد_يس_ملف_يجنوريد` | `yamllint.config.YamlLintConfig.is_file_ignored` | دالة |
| `يامل_لينت_إعداد_يامل_لينت_إعداد_يس_يامل_ملف` | `yamllint.config.YamlLintConfig.is_yaml_file` | دالة |
| `يامل_لينت_إعداد_يامل_لينت_إعداد_ينابليد_روليس` | `yamllint.config.YamlLintConfig.enabled_rules` | دالة |
| `يامل_لينت_بارسير_توكين` | `yamllint.parser.Token` | دالة |
| `يامل_لينت_بارسير_توكين_ور_كومينت_جينيراتور` | `yamllint.parser.token_or_comment_generator` | دالة |
| `يامل_لينت_بارسير_توكين_ور_كومينت_ور_سطر_جينيراتور` | `yamllint.parser.token_or_comment_or_line_generator` | دالة |
| `يامل_لينت_بارسير_سطر` | `yamllint.parser.Line` | دالة |
| `يامل_لينت_بارسير_سطر_جينيراتور` | `yamllint.parser.line_generator` | دالة |
| `يامل_لينت_بارسير_كومينت` | `yamllint.parser.Comment` | دالة |
| `يامل_لينت_بارسير_كومينت_يس_ينلين` | `yamllint.parser.Comment.is_inline` | دالة |
| `يامل_لينت_بارسير_كومينتس_بيتوين_توكينس` | `yamllint.parser.comments_between_tokens` | دالة |
| `يامل_لينت_ديكودير_أسطر_ين_فيليس` | `yamllint.decoder.lines_in_files` | دالة |
| `يامل_لينت_ديكودير_اوتو_ديكود` | `yamllint.decoder.auto_decode` | دالة |
| `يامل_لينت_ديكودير_ديتيكت_ينكودينج` | `yamllint.decoder.detect_encoding` | دالة |
| `يامل_لينت_روليس_انتشورس_تشيك` | `yamllint.rules.anchors.check` | دالة |
| `يامل_لينت_روليس_براسيس_تشيك` | `yamllint.rules.braces.check` | دالة |
| `يامل_لينت_روليس_براكيتس_تشيك` | `yamllint.rules.brackets.check` | دالة |
| `يامل_لينت_روليس_تروثي_تشيك` | `yamllint.rules.truthy.check` | دالة |
| `يامل_لينت_روليس_تروثي_يامل_سبيك_فيرسيون_فور_دوكومينت` | `yamllint.rules.truthy.yaml_spec_version_for_document` | دالة |
| `يامل_لينت_روليس_تريلينج_سباسيس_تشيك` | `yamllint.rules.trailing_spaces.check` | دالة |
| `يامل_لينت_روليس_جديد_أسطر_تشيك` | `yamllint.rules.new_lines.check` | دالة |
| `يامل_لينت_روليس_جديد_سطر_عند_نهاية_من_ملف_تشيك` | `yamllint.rules.new_line_at_end_of_file.check` | دالة |
| `يامل_لينت_روليس_جلب` | `yamllint.rules.get` | دالة |
| `يامل_لينت_روليس_دوكومينت_بدء_تشيك` | `yamllint.rules.document_start.check` | دالة |
| `يامل_لينت_روليس_دوكومينت_نهاية_تشيك` | `yamllint.rules.document_end.check` | دالة |
| `يامل_لينت_روليس_سطر_طول_تشيك` | `yamllint.rules.line_length.check` | دالة |
| `يامل_لينت_روليس_سطر_طول_تشيك_ينلين_مابينج` | `yamllint.rules.line_length.check_inline_mapping` | دالة |
| `يامل_لينت_روليس_عشري_قيم_تشيك` | `yamllint.rules.float_values.check` | دالة |
| `يامل_لينت_روليس_كوتيد_سترينجس_تشيك` | `yamllint.rules.quoted_strings.check` | دالة |
| `يامل_لينت_روليس_كوتيد_سترينجس_فاليدات` | `yamllint.rules.quoted_strings.VALIDATE` | دالة |
| `يامل_لينت_روليس_كولونس_تشيك` | `yamllint.rules.colons.check` | دالة |
| `يامل_لينت_روليس_كوماس_تشيك` | `yamllint.rules.commas.check` | دالة |
| `يامل_لينت_روليس_كومون_جلب_ريل_نهاية_سطر` | `yamllint.rules.common.get_real_end_line` | دالة |
| `يامل_لينت_روليس_كومون_جلب_سطر_يندينت` | `yamllint.rules.common.get_line_indent` | دالة |
| `يامل_لينت_روليس_كومون_سباسيس_بعد` | `yamllint.rules.common.spaces_after` | دالة |
| `يامل_لينت_روليس_كومون_سباسيس_قبل` | `yamllint.rules.common.spaces_before` | دالة |
| `يامل_لينت_روليس_كومون_يس_يكسبليسيت_مفتاح` | `yamllint.rules.common.is_explicit_key` | دالة |
| `يامل_لينت_روليس_كومينتس_تشيك` | `yamllint.rules.comments.check` | دالة |
| `يامل_لينت_روليس_كومينتس_يندينتاتيون_تشيك` | `yamllint.rules.comments_indentation.check` | دالة |
| `يامل_لينت_روليس_مفتاح_دوبليكاتيس_بارينت` | `yamllint.rules.key_duplicates.Parent` | دالة |
| `يامل_لينت_روليس_مفتاح_دوبليكاتيس_تشيك` | `yamllint.rules.key_duplicates.check` | دالة |
| `يامل_لينت_روليس_مفتاح_ورديرينج_بارينت` | `yamllint.rules.key_ordering.Parent` | دالة |
| `يامل_لينت_روليس_مفتاح_ورديرينج_تشيك` | `yamllint.rules.key_ordering.check` | دالة |
| `يامل_لينت_روليس_هيفينس_تشيك` | `yamllint.rules.hyphens.check` | دالة |
| `يامل_لينت_روليس_وكتال_قيم_تشيك` | `yamllint.rules.octal_values.check` | دالة |
| `يامل_لينت_روليس_يمبتي_أسطر_تشيك` | `yamllint.rules.empty_lines.check` | دالة |
| `يامل_لينت_روليس_يمبتي_قيم_تشيك` | `yamllint.rules.empty_values.check` | دالة |
| `يامل_لينت_روليس_يندينتاتيون_بارينت` | `yamllint.rules.indentation.Parent` | دالة |
| `يامل_لينت_روليس_يندينتاتيون_تشيك` | `yamllint.rules.indentation.check` | دالة |
| `يامل_لينت_روليس_يندينتاتيون_تشيك_سكالار_يندينتاتيون` | `yamllint.rules.indentation.check_scalar_indentation` | دالة |
| `يامل_لينت_كلي_جد_بروجيكت_إعداد_فيليباث` | `yamllint.cli.find_project_config_filepath` | دالة |
| `يامل_لينت_كلي_جد_فيليس_ريكورسيفيلي` | `yamllint.cli.find_files_recursively` | دالة |
| `يامل_لينت_كلي_سوبورتس_كولور` | `yamllint.cli.supports_color` | دالة |
| `يامل_لينت_كلي_شغّل` | `yamllint.cli.run` | دالة |
| `يامل_لينت_كلي_شو_بروبليمس` | `yamllint.cli.show_problems` | دالة |
| `يامل_لينت_كلي_فورمات` | `yamllint.cli.Format` | دالة |
| `يامل_لينت_كلي_فورمات_بارسابل` | `yamllint.cli.Format.parsable` | دالة |
| `يامل_لينت_كلي_فورمات_جيثوب` | `yamllint.cli.Format.github` | دالة |
| `يامل_لينت_كلي_فورمات_ستاندارد` | `yamllint.cli.Format.standard` | دالة |
| `يامل_لينت_كلي_فورمات_ستاندارد_كولور` | `yamllint.cli.Format.standard_color` | دالة |
| `يامل_لينت_لينتير_جلب_سينتاكس_خطأ` | `yamllint.linter.get_syntax_error` | دالة |
| `يامل_لينت_لينتير_جلب_كوسميتيك_بروبليمس` | `yamllint.linter.get_cosmetic_problems` | دالة |
| `يامل_لينت_لينتير_شغّل` | `yamllint.linter.run` | دالة |
| `يامل_لينت_لينتير_لينت_بروبليم` | `yamllint.linter.LintProblem` | دالة |
| `يامل_لينت_APP_NAME` | `yamllint.APP_NAME` | ثابت |
| `يامل_لينت_APP_ديسكريبتيون` | `yamllint.APP_DESCRIPTION` | ثابت |
| `يامل_لينت_APP_فيرسيون` | `yamllint.APP_VERSION` | ثابت |
| `يامل_لينت_روليس_انتشورس_ID` | `yamllint.rules.anchors.ID` | ثابت |
| `يامل_لينت_روليس_انتشورس_TYPE` | `yamllint.rules.anchors.TYPE` | ثابت |
| `يامل_لينت_روليس_براسيس_ID` | `yamllint.rules.braces.ID` | ثابت |
| `يامل_لينت_روليس_براسيس_TYPE` | `yamllint.rules.braces.TYPE` | ثابت |
| `يامل_لينت_روليس_براكيتس_ID` | `yamllint.rules.brackets.ID` | ثابت |
| `يامل_لينت_روليس_براكيتس_TYPE` | `yamllint.rules.brackets.TYPE` | ثابت |
| `يامل_لينت_روليس_تروثي_ID` | `yamllint.rules.truthy.ID` | ثابت |
| `يامل_لينت_روليس_تروثي_TYPE` | `yamllint.rules.truthy.TYPE` | ثابت |
| `يامل_لينت_روليس_تريلينج_سباسيس_ID` | `yamllint.rules.trailing_spaces.ID` | ثابت |
| `يامل_لينت_روليس_تريلينج_سباسيس_TYPE` | `yamllint.rules.trailing_spaces.TYPE` | ثابت |
| `يامل_لينت_روليس_جديد_أسطر_ID` | `yamllint.rules.new_lines.ID` | ثابت |
| `يامل_لينت_روليس_جديد_أسطر_TYPE` | `yamllint.rules.new_lines.TYPE` | ثابت |
| `يامل_لينت_روليس_جديد_سطر_عند_نهاية_من_ملف_ID` | `yamllint.rules.new_line_at_end_of_file.ID` | ثابت |
| `يامل_لينت_روليس_جديد_سطر_عند_نهاية_من_ملف_TYPE` | `yamllint.rules.new_line_at_end_of_file.TYPE` | ثابت |
| `يامل_لينت_روليس_دوكومينت_بدء_ID` | `yamllint.rules.document_start.ID` | ثابت |
| `يامل_لينت_روليس_دوكومينت_بدء_TYPE` | `yamllint.rules.document_start.TYPE` | ثابت |
| `يامل_لينت_روليس_دوكومينت_نهاية_ID` | `yamllint.rules.document_end.ID` | ثابت |
| `يامل_لينت_روليس_دوكومينت_نهاية_TYPE` | `yamllint.rules.document_end.TYPE` | ثابت |
| `يامل_لينت_روليس_سطر_طول_ID` | `yamllint.rules.line_length.ID` | ثابت |
| `يامل_لينت_روليس_سطر_طول_TYPE` | `yamllint.rules.line_length.TYPE` | ثابت |
| `يامل_لينت_روليس_عشري_قيم_ID` | `yamllint.rules.float_values.ID` | ثابت |
| `يامل_لينت_روليس_عشري_قيم_TYPE` | `yamllint.rules.float_values.TYPE` | ثابت |
| `يامل_لينت_روليس_كوتيد_سترينجس_ID` | `yamllint.rules.quoted_strings.ID` | ثابت |
| `يامل_لينت_روليس_كوتيد_سترينجس_TYPE` | `yamllint.rules.quoted_strings.TYPE` | ثابت |
| `يامل_لينت_روليس_كوتيد_سترينجس_افتراضي_سكالار_TAG` | `yamllint.rules.quoted_strings.DEFAULT_SCALAR_TAG` | ثابت |
| `يامل_لينت_روليس_كولونس_ID` | `yamllint.rules.colons.ID` | ثابت |
| `يامل_لينت_روليس_كولونس_TYPE` | `yamllint.rules.colons.TYPE` | ثابت |
| `يامل_لينت_روليس_كوماس_ID` | `yamllint.rules.commas.ID` | ثابت |
| `يامل_لينت_روليس_كوماس_TYPE` | `yamllint.rules.commas.TYPE` | ثابت |
| `يامل_لينت_روليس_كومينتس_ID` | `yamllint.rules.comments.ID` | ثابت |
| `يامل_لينت_روليس_كومينتس_TYPE` | `yamllint.rules.comments.TYPE` | ثابت |
| `يامل_لينت_روليس_كومينتس_يندينتاتيون_ID` | `yamllint.rules.comments_indentation.ID` | ثابت |
| `يامل_لينت_روليس_كومينتس_يندينتاتيون_TYPE` | `yamllint.rules.comments_indentation.TYPE` | ثابت |
| `يامل_لينت_روليس_مفتاح_دوبليكاتيس_ID` | `yamllint.rules.key_duplicates.ID` | ثابت |
| `يامل_لينت_روليس_مفتاح_دوبليكاتيس_MAP` | `yamllint.rules.key_duplicates.MAP` | ثابت |
| `يامل_لينت_روليس_مفتاح_دوبليكاتيس_SEQ` | `yamllint.rules.key_duplicates.SEQ` | ثابت |
| `يامل_لينت_روليس_مفتاح_دوبليكاتيس_TYPE` | `yamllint.rules.key_duplicates.TYPE` | ثابت |
| `يامل_لينت_روليس_مفتاح_ورديرينج_ID` | `yamllint.rules.key_ordering.ID` | ثابت |
| `يامل_لينت_روليس_مفتاح_ورديرينج_MAP` | `yamllint.rules.key_ordering.MAP` | ثابت |
| `يامل_لينت_روليس_مفتاح_ورديرينج_SEQ` | `yamllint.rules.key_ordering.SEQ` | ثابت |
| `يامل_لينت_روليس_مفتاح_ورديرينج_TYPE` | `yamllint.rules.key_ordering.TYPE` | ثابت |
| `يامل_لينت_روليس_هيفينس_ID` | `yamllint.rules.hyphens.ID` | ثابت |
| `يامل_لينت_روليس_هيفينس_TYPE` | `yamllint.rules.hyphens.TYPE` | ثابت |
| `يامل_لينت_روليس_وكتال_قيم_ID` | `yamllint.rules.octal_values.ID` | ثابت |
| `يامل_لينت_روليس_وكتال_قيم_TYPE` | `yamllint.rules.octal_values.TYPE` | ثابت |
| `يامل_لينت_روليس_يمبتي_أسطر_ID` | `yamllint.rules.empty_lines.ID` | ثابت |
| `يامل_لينت_روليس_يمبتي_أسطر_TYPE` | `yamllint.rules.empty_lines.TYPE` | ثابت |
| `يامل_لينت_روليس_يمبتي_قيم_ID` | `yamllint.rules.empty_values.ID` | ثابت |
| `يامل_لينت_روليس_يمبتي_قيم_TYPE` | `yamllint.rules.empty_values.TYPE` | ثابت |
| `يامل_لينت_روليس_يندينتاتيون_B_ENT` | `yamllint.rules.indentation.B_ENT` | ثابت |
| `يامل_لينت_روليس_يندينتاتيون_B_MAP` | `yamllint.rules.indentation.B_MAP` | ثابت |
| `يامل_لينت_روليس_يندينتاتيون_B_SEQ` | `yamllint.rules.indentation.B_SEQ` | ثابت |
| `يامل_لينت_روليس_يندينتاتيون_F_MAP` | `yamllint.rules.indentation.F_MAP` | ثابت |
| `يامل_لينت_روليس_يندينتاتيون_F_SEQ` | `yamllint.rules.indentation.F_SEQ` | ثابت |
| `يامل_لينت_روليس_يندينتاتيون_ID` | `yamllint.rules.indentation.ID` | ثابت |
| `يامل_لينت_روليس_يندينتاتيون_KEY` | `yamllint.rules.indentation.KEY` | ثابت |
| `يامل_لينت_روليس_يندينتاتيون_ROOT` | `yamllint.rules.indentation.ROOT` | ثابت |
| `يامل_لينت_روليس_يندينتاتيون_TYPE` | `yamllint.rules.indentation.TYPE` | ثابت |
| `يامل_لينت_روليس_يندينتاتيون_VAL` | `yamllint.rules.indentation.VAL` | ثابت |
| `يامل_لينت_كلي_APP_NAME` | `yamllint.cli.APP_NAME` | ثابت |
| `يامل_لينت_كلي_APP_ديسكريبتيون` | `yamllint.cli.APP_DESCRIPTION` | ثابت |
| `يامل_لينت_كلي_APP_فيرسيون` | `yamllint.cli.APP_VERSION` | ثابت |
