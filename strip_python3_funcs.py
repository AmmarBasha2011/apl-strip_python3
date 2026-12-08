"""مولّد تلقائياً — مكتبة strip_python3 لـ APL.

مكتبة strip_python3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية strip_python3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRIP_PYTHON3_FUNCS = {
    "ستريب_بيثون_3_است_كومينتس_بارس": "strip_python3.ast_comments.parse",
    "ستريب_بيثون_3_است_كومينتس_بر_كومبيل_فيكسير": "strip_python3.ast_comments.pre_compile_fixer",
    "ستريب_بيثون_3_است_كومينتس_كومينت": "strip_python3.ast_comments.Comment",
    "ستريب_بيثون_3_است_كومينتس_ونبارس": "strip_python3.ast_comments.unparse",
    "ستريب_بيثون_3_ستريب_بيثون_3_F_نص_إلى_فورمات_ترانسفورمير": "strip_python3.strip_python3.FStringToFormatTransformer",
    "ستريب_بيثون_3_ستريب_بيثون_3_F_نص_إلى_فورمات_ترانسفورمير_فيسيت_جوينيد_نص": "strip_python3.strip_python3.FStringToFormatTransformer.visit_JoinedStr",
    "ستريب_بيثون_3_ستريب_بيثون_3_F_نص_إلى_فورمات_ترانسفورمير_فيسيت_فورماتيد_قيمة": "strip_python3.strip_python3.FStringToFormatTransformer.visit_FormattedValue",
    "ستريب_بيثون_3_ستريب_بيثون_3_F_نص_إلى_فورمات_ترانسفورمير_نص_فورمات": "strip_python3.strip_python3.FStringToFormatTransformer.string_format",
    "ستريب_بيثون_3_ستريب_بيثون_3_F_نص_فروم_فار_لوكالس_فورمات": "strip_python3.strip_python3.FStringFromVarLocalsFormat",
    "ستريب_بيثون_3_ستريب_بيثون_3_F_نص_فروم_فار_لوكالس_فورمات_التالي_بودي": "strip_python3.strip_python3.FStringFromVarLocalsFormat.next_body",
    "ستريب_بيثون_3_ستريب_بيثون_3_F_نص_فروم_لوكالس_فورمات": "strip_python3.strip_python3.FStringFromLocalsFormat",
    "ستريب_بيثون_3_ستريب_بيثون_3_F_نص_فروم_لوكالس_فورمات_فيسيت_استدعاء": "strip_python3.strip_python3.FStringFromLocalsFormat.visit_Call",
    "ستريب_بيثون_3_ستريب_بيثون_3_أنواع_36": "strip_python3.strip_python3.Types36",
    "ستريب_بيثون_3_ستريب_بيثون_3_أنواع_36_2": "strip_python3.strip_python3.types36",
    "ستريب_بيثون_3_ستريب_بيثون_3_أنواع_36_احذف_تيبيهينتس": "strip_python3.strip_python3.types36_remove_typehints",
    "ستريب_بيثون_3_ستريب_بيثون_3_أنواع_ترانسفورمير": "strip_python3.strip_python3.TypesTransformer",
    "ستريب_بيثون_3_ستريب_بيثون_3_أنواع_ترانسفورمير_فيسيت_بين_وب": "strip_python3.strip_python3.TypesTransformer.visit_BinOp",
    "ستريب_بيثون_3_ستريب_بيثون_3_أنواع_ترانسفورمير_فيسيت_سوبسكريبت": "strip_python3.strip_python3.TypesTransformer.visit_Subscript",
    "ستريب_بيثون_3_ستريب_بيثون_3_أنواع_ين_انوتاتيون": "strip_python3.strip_python3.types_in_annotation",
    "ستريب_بيثون_3_ستريب_بيثون_3_إلى_صحيح": "strip_python3.strip_python3.to_int",
    "ستريب_بيثون_3_ستريب_بيثون_3_احذف_بوسونلي_ارجس": "strip_python3.strip_python3.RemovePosonlyArgs",
    "ستريب_بيثون_3_ستريب_بيثون_3_احذف_بوسونلي_ارجس_فيسيت_فونكتيون_ديف": "strip_python3.strip_python3.RemovePosonlyArgs.visit_FunctionDef",
    "ستريب_بيثون_3_ستريب_بيثون_3_است_بارس": "strip_python3.strip_python3.ast_parse",
    "ستريب_بيثون_3_ستريب_بيثون_3_است_ونبارس": "strip_python3.strip_python3.ast_unparse",
    "ستريب_بيثون_3_ستريب_بيثون_3_انسخ_لوكاتيون": "strip_python3.strip_python3.copy_location",
    "ستريب_بيثون_3_ستريب_بيثون_3_بلوك_ترانسفورمير": "strip_python3.strip_python3.BlockTransformer",
    "ستريب_بيثون_3_ستريب_بيثون_3_بلوك_ترانسفورمير_التالي_بودي": "strip_python3.strip_python3.BlockTransformer.next_body",
    "ستريب_بيثون_3_ستريب_بيثون_3_بلوك_ترانسفورمير_جينيريك_فيسيت_2": "strip_python3.strip_python3.BlockTransformer.generic_visit2",
    "ستريب_بيثون_3_ستريب_بيثون_3_بلوك_ترانسفورمير_دون_بودي": "strip_python3.strip_python3.BlockTransformer.done_body",
    "ستريب_بيثون_3_ستريب_بيثون_3_بلوك_ترانسفورمير_فيسيت": "strip_python3.strip_python3.BlockTransformer.visit",
    "ستريب_بيثون_3_ستريب_بيثون_3_بلوك_ترانسفورمير_فيسيت_2": "strip_python3.strip_python3.BlockTransformer.visit2",
    "ستريب_بيثون_3_ستريب_بيثون_3_بي_انسخ_يمبورتس": "strip_python3.strip_python3.pyi_copy_imports",
    "ستريب_بيثون_3_ستريب_بيثون_3_بي_مودول": "strip_python3.strip_python3.pyi_module",
    "ستريب_بيثون_3_ستريب_بيثون_3_ترانسفورمفيليس": "strip_python3.strip_python3.transformfiles",
    "ستريب_بيثون_3_ستريب_بيثون_3_ترانسفورمير_سينتاكس_خطأ": "strip_python3.strip_python3.TransformerSyntaxError",
    "ستريب_بيثون_3_ستريب_بيثون_3_تيبيد_قاموس_إلى_قاموس_ترانسفورمير": "strip_python3.strip_python3.TypedDictToDictTransformer",
    "ستريب_بيثون_3_ستريب_بيثون_3_تيبيد_قاموس_إلى_قاموس_ترانسفورمير_فيسيت": "strip_python3.strip_python3.TypedDictToDictTransformer.visit",
    "ستريب_بيثون_3_ستريب_بيثون_3_تيبيد_قاموس_إلى_قاموس_ترانسفورمير_فيسيت_كلاس_ديف": "strip_python3.strip_python3.TypedDictToDictTransformer.visit_ClassDef",
    "ستريب_بيثون_3_ستريب_بيثون_3_جلب_سيمبل_تيبيهينت": "strip_python3.strip_python3.get_simple_typehint",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_انوتاتيون": "strip_python3.strip_python3.DetectAnnotation",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_انوتاتيون_فيسيت_اتريبوت": "strip_python3.strip_python3.DetectAnnotation.visit_Attribute",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_انوتاتيون_فيسيت_اسم": "strip_python3.strip_python3.DetectAnnotation.visit_Name",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_هينتس": "strip_python3.strip_python3.DetectHints",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_هينتس_فيسيت_ان_اسيجن": "strip_python3.strip_python3.DetectHints.visit_AnnAssign",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_هينتس_فيسيت_فونكتيون_ديف": "strip_python3.strip_python3.DetectHints.visit_FunctionDef",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_هينتس_فيسيت_يمبورت_فروم": "strip_python3.strip_python3.DetectHints.visit_ImportFrom",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_يمبورتس_ترانسفورمير": "strip_python3.strip_python3.DetectImportsTransformer",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_يمبورتس_ترانسفورمير_فيسيت_يمبورت": "strip_python3.strip_python3.DetectImportsTransformer.visit_Import",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_يمبورتس_ترانسفورمير_فيسيت_يمبورت_فروم": "strip_python3.strip_python3.DetectImportsTransformer.visit_ImportFrom",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_يمبورتيد_فونكتيون_كالس": "strip_python3.strip_python3.DetectImportedFunctionCalls",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_يمبورتيد_فونكتيون_كالس_فيسيت_استدعاء": "strip_python3.strip_python3.DetectImportedFunctionCalls.visit_Call",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_يمبورتيد_فونكتيون_كالس_فيسيت_ديف": "strip_python3.strip_python3.DetectImportedFunctionCalls.visit_Div",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديتيكت_يمبورتيد_فونكتيون_كالس_فيسيت_يمبورت": "strip_python3.strip_python3.DetectImportedFunctionCalls.visit_Import",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديفين_يف_بيثون_2": "strip_python3.strip_python3.DefineIfPython2",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديفين_يف_بيثون_2_فيسيت": "strip_python3.strip_python3.DefineIfPython2.visit",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديفين_يف_بيثون_3": "strip_python3.strip_python3.DefineIfPython3",
    "ستريب_بيثون_3_ستريب_بيثون_3_ديفين_يف_بيثون_3_فيسيت": "strip_python3.strip_python3.DefineIfPython3.visit",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريبلاك_استدعاء_نتيجة": "strip_python3.strip_python3.ReplaceCallResult",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريبلاك_تاريخ_ووقت_فروميسوفورمات": "strip_python3.strip_python3.replace_datetime_fromisoformat",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريبلاك_سوبروسيس_شغّل": "strip_python3.strip_python3.replace_subprocess_run",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريبلاك_سيلف_حسب_تيبيفار": "strip_python3.strip_python3.ReplaceSelfByTypevar",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريبلاك_سيلف_حسب_تيبيفار_فيسيت_2_كلاس_ديف": "strip_python3.strip_python3.ReplaceSelfByTypevar.visit2_ClassDef",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريبلاك_وقت_مونوتونيك": "strip_python3.strip_python3.replace_time_monotonic",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريبلاك_وقت_مونوتونيك_نس": "strip_python3.strip_python3.replace_time_monotonic_ns",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريبلاك_يسينستانك_أساس_نوع": "strip_python3.strip_python3.ReplaceIsinstanceBaseType",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريبلاك_يسينستانك_أساس_نوع_فيسيت_استدعاء": "strip_python3.strip_python3.ReplaceIsinstanceBaseType.visit_Call",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت": "strip_python3.strip_python3.RequireImport",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت_أضف": "strip_python3.strip_python3.RequireImport.add",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت_ألحق": "strip_python3.strip_python3.RequireImport.append",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت_فروم": "strip_python3.strip_python3.RequireImportFrom",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت_فروم_أضف": "strip_python3.strip_python3.RequireImportFrom.add",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت_فروم_ألحق": "strip_python3.strip_python3.RequireImportFrom.append",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت_فروم_احذف": "strip_python3.strip_python3.RequireImportFrom.remove",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت_فروم_ريموفيفروم": "strip_python3.strip_python3.RequireImportFrom.removefrom",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت_فروم_فيسيت": "strip_python3.strip_python3.RequireImportFrom.visit",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت_فروم_يمبورتفروم": "strip_python3.strip_python3.RequireImportFrom.importfrom",
    "ستريب_بيثون_3_ستريب_بيثون_3_ريكوير_يمبورت_فيسيت": "strip_python3.strip_python3.RequireImport.visit",
    "ستريب_بيثون_3_ستريب_بيثون_3_ستريب_بيثون_ترانسفورمير": "strip_python3.strip_python3.StripPythonTransformer",
    "ستريب_بيثون_3_ستريب_بيثون_3_ستريب_بيثون_ترانسفورمير_فيسيت": "strip_python3.strip_python3.StripPythonTransformer.visit",
    "ستريب_بيثون_3_ستريب_بيثون_3_ستريب_نوع_هينتس": "strip_python3.strip_python3.StripTypeHints",
    "ستريب_بيثون_3_ستريب_بيثون_3_ستريب_نوع_هينتس_فيسيت_استدعاء": "strip_python3.strip_python3.StripTypeHints.visit_Call",
    "ستريب_بيثون_3_ستريب_بيثون_3_ستريب_نوع_هينتس_فيسيت_ان_اسيجن": "strip_python3.strip_python3.StripTypeHints.visit_AnnAssign",
    "ستريب_بيثون_3_ستريب_بيثون_3_ستريب_نوع_هينتس_فيسيت_فونكتيون_ديف": "strip_python3.strip_python3.StripTypeHints.visit_FunctionDef",
    "ستريب_بيثون_3_ستريب_بيثون_3_ستريب_نوع_هينتس_فيسيت_كلاس_ديف": "strip_python3.strip_python3.StripTypeHints.visit_ClassDef",
    "ستريب_بيثون_3_ستريب_بيثون_3_ستريب_نوع_هينتس_فيسيت_يمبورت_فروم": "strip_python3.strip_python3.StripTypeHints.visit_ImportFrom",
    "ستريب_بيثون_3_ستريب_بيثون_3_كاتش_الياس_عند_OS_خطأ": "strip_python3.strip_python3.CatchAliasOnOSError",
    "ستريب_بيثون_3_ستريب_بيثون_3_كاتش_الياس_عند_OS_خطأ_فيسيت_يكسيبت_هاندلير": "strip_python3.strip_python3.CatchAliasOnOSError.visit_ExceptHandler",
    "ستريب_بيثون_3_ستريب_بيثون_3_كمدلين_ضبط_ديفاولتس_فروم": "strip_python3.strip_python3.cmdline_set_defaults_from",
    "ستريب_بيثون_3_ستريب_بيثون_3_مين": "strip_python3.strip_python3.main",
    "ستريب_بيثون_3_ستريب_بيثون_3_ناميد_صف_إلى_كوليكتيونس_ترانسفورمير": "strip_python3.strip_python3.NamedTupleToCollectionsTransformer",
    "ستريب_بيثون_3_ستريب_بيثون_3_ناميد_صف_إلى_كوليكتيونس_ترانسفورمير_فيسيت": "strip_python3.strip_python3.NamedTupleToCollectionsTransformer.visit",
    "ستريب_بيثون_3_ستريب_بيثون_3_ناميد_صف_إلى_كوليكتيونس_ترانسفورمير_فيسيت_كلاس_ديف": "strip_python3.strip_python3.NamedTupleToCollectionsTransformer.visit_ClassDef",
    "ستريب_بيثون_3_ستريب_بيثون_3_نص_4": "strip_python3.strip_python3.text4",
    "ستريب_بيثون_3_ستريب_بيثون_3_والروس_ترانسفورمير": "strip_python3.strip_python3.WalrusTransformer",
    "ستريب_بيثون_3_ستريب_بيثون_3_والروس_ترانسفورمير_فيسيت_2_يف": "strip_python3.strip_python3.WalrusTransformer.visit2_If",
    "ستريب_بيثون_3_ستريب_بيثون_3_وانت": "strip_python3.strip_python3.Want",
    "ستريب_بيثون_3_ستريب_بيثون_3_وبتيونال_أنواع_36": "strip_python3.strip_python3.OptionalTypes36",
    "ستريب_بيثون_3_ستريب_بيثون_3_وهيل_والروس_ترانسفورمير": "strip_python3.strip_python3.WhileWalrusTransformer",
    "ستريب_بيثون_3_ستريب_بيثون_3_وهيل_والروس_ترانسفورمير_فيسيت_2_وهيل": "strip_python3.strip_python3.WhileWalrusTransformer.visit2_While",
    "ستريب_بيثون_3_ستريب_بيثون_3_يكستراكت_نوع_هينتس": "strip_python3.strip_python3.ExtractTypeHints",
    "ستريب_بيثون_3_ستريب_بيثون_3_يكستراكت_نوع_هينتس_فيسيت": "strip_python3.strip_python3.ExtractTypeHints.visit",
    "ستريب_بيثون_3_قتومل_ديكودير_TOML_ديكود_خطأ": "strip_python3.qtoml_decoder.TOMLDecodeError",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_اري": "strip_python3.qtoml_decoder.parse_array",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_تابليسبيك": "strip_python3.qtoml_decoder.parse_tablespec",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_تاريخ_ووقت": "strip_python3.qtoml_decoder.parse_datetime",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_ثرواوي": "strip_python3.qtoml_decoder.parse_throwaway",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_حالة": "strip_python3.qtoml_decoder.ParseState",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_حالة_ادفانك": "strip_python3.qtoml_decoder.ParseState.advance",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_حالة_ادفانك_ثراوغ_كلاس": "strip_python3.qtoml_decoder.ParseState.advance_through_class",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_حالة_ادفانك_ونتيل": "strip_python3.qtoml_decoder.ParseState.advance_until",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_حالة_باكتراك": "strip_python3.qtoml_decoder.ParseState.backtrack",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_حالة_جلب": "strip_python3.qtoml_decoder.ParseState.get",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_حالة_طول": "strip_python3.qtoml_decoder.ParseState.len",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_حالة_عند_نص": "strip_python3.qtoml_decoder.ParseState.at_string",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_حالة_عند_نهاية": "strip_python3.qtoml_decoder.ParseState.at_end",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_ديسباتش_نص": "strip_python3.qtoml_decoder.parse_dispatch_string",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_زوج": "strip_python3.qtoml_decoder.parse_pair",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_صحيح": "strip_python3.qtoml_decoder.parse_int",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_عشري": "strip_python3.qtoml_decoder.parse_float",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_قيمة": "strip_python3.qtoml_decoder.parse_value",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_كيليست": "strip_python3.qtoml_decoder.parse_keylist",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_مفتاح": "strip_python3.qtoml_decoder.parse_key",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_نص": "strip_python3.qtoml_decoder.parse_string",
    "ستريب_بيثون_3_قتومل_ديكودير_بارس_ينلين_تابل": "strip_python3.qtoml_decoder.parse_inline_table",
    "ستريب_بيثون_3_قتومل_ديكودير_بروك_كل": "strip_python3.qtoml_decoder.proc_kl",
    "ستريب_بيثون_3_قتومل_ديكودير_تاريخ_فروم_نص": "strip_python3.qtoml_decoder.date_from_string",
    "ستريب_بيثون_3_قتومل_ديكودير_تاريخ_ووقت_فروم_نص": "strip_python3.qtoml_decoder.datetime_from_string",
    "ستريب_بيثون_3_قتومل_ديكودير_حمّل": "strip_python3.qtoml_decoder.load",
    "ستريب_بيثون_3_قتومل_ديكودير_كلاس_ربارتيتيون": "strip_python3.qtoml_decoder.class_rpartition",
    "ستريب_بيثون_3_قتومل_ديكودير_كلاس_قسّم": "strip_python3.qtoml_decoder.class_partition",
    "ستريب_بيثون_3_قتومل_ديكودير_لودس": "strip_python3.qtoml_decoder.loads",
    "ستريب_بيثون_3_قتومل_ديكودير_هل_تاريخ_ور_وقت": "strip_python3.qtoml_decoder.is_date_or_time",
    "ستريب_بيثون_3_قتومل_ديكودير_وقت_فروم_نص": "strip_python3.qtoml_decoder.time_from_string",
}

STRIP_PYTHON3_CONSTS = {
    "ستريب_بيثون_3_ستريب_بيثون_3_DEBUG_COPY": "strip_python3.strip_python3.DEBUG_COPY",
    "ستريب_بيثون_3_ستريب_بيثون_3_DEBUG_TOML": "strip_python3.strip_python3.DEBUG_TOML",
    "ستريب_بيثون_3_ستريب_بيثون_3_DEBUG_تيبينج": "strip_python3.strip_python3.DEBUG_TYPING",
    "ستريب_بيثون_3_ستريب_بيثون_3_EACH_ابيند2": "strip_python3.strip_python3.EACH_APPEND2",
    "ستريب_بيثون_3_ستريب_بيثون_3_EACH_ريموفي3": "strip_python3.strip_python3.EACH_REMOVE3",
    "ستريب_بيثون_3_ستريب_بيثون_3_EACH_ينبلاك": "strip_python3.strip_python3.EACH_INPLACE",
    "ستريب_بيثون_3_ستريب_بيثون_3_HINT": "strip_python3.strip_python3.HINT",
    "ستريب_بيثون_3_ستريب_بيثون_3_NIX": "strip_python3.strip_python3.NIX",
    "ستريب_بيثون_3_ستريب_بيثون_3_NOTE": "strip_python3.strip_python3.NOTE",
    "ستريب_بيثون_3_ستريب_بيثون_3_OK": "strip_python3.strip_python3.OK",
    "ستريب_بيثون_3_ستريب_بيثون_3_TYPE_تشيكينج": "strip_python3.strip_python3.TYPE_CHECKING",
}

IMPORT_MODULES = ['strip_python3', 'strip_python3.ast_comments', 'strip_python3.qtoml_decoder', 'strip_python3.strip_python3']
IMPORT_CHECK = r"(?<![\w.])(?:strip_python3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRIP_PYTHON3_HELP = [
    "# strip_python3 - مكتبة strip_python3 للغة APL",
]

_STRIP_PYTHON3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _strip_python3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRIP_PYTHON3_CONSTS:
        return STRIP_PYTHON3_CONSTS[word]
    if word in STRIP_PYTHON3_FUNCS:
        return STRIP_PYTHON3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRIP_PYTHON3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRIP_PYTHON3_TOKEN.sub(_strip_python3_replace, text)
