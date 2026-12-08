"""مولّد تلقائياً — مكتبة ieeu لـ APL.

مكتبة ieeU للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ieeU، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IEEU_FUNCS = {
    "ي_U_إعداد_إعداد": "ieeU.config.Config",
    "ي_U_إعداد_إعداد_حمّل": "ieeU.config.Config.load",
    "ي_U_إعداد_إعداد_فاليدات": "ieeU.config.Config.validate",
    "ي_U_بروسيسور_بروسيس_نتيجة": "ieeU.processor.ProcessResult",
    "ي_U_بروسيسور_بروسيسور": "ieeU.processor.Processor",
    "ي_U_بروسيسور_بروسيسور_بروسيس_بدف": "ieeU.processor.Processor.process_pdf",
    "ي_U_بروسيسور_بروسيسور_بروسيس_ديريكتوري": "ieeU.processor.Processor.process_directory",
    "ي_U_فلم_API_خطأ_نوع": "ieeU.vlm.APIErrorType",
    "ي_U_فلم_VLM_كلينت": "ieeU.vlm.VLMClient",
    "ي_U_فلم_VLM_كلينت_ديسكريب_يماج": "ieeU.vlm.VLMClient.describe_image",
    "ي_U_فلم_VLM_كلينت_ديسكريب_يماجيس_باتش": "ieeU.vlm.VLMClient.describe_images_batch",
    "ي_U_فلم_VLM_كلينت_ديسكريب_يماجيس_باتش_سيمبل": "ieeU.vlm.VLMClient.describe_images_batch_simple",
    "ي_U_فلم_باتش_نتيجة": "ieeU.vlm.BatchResult",
    "ي_U_كلي_مين": "ieeU.cli.main",
    "ي_U_لوجير_لوجير": "ieeU.logger.Logger",
    "ي_U_لوجير_لوجير_سجل_اوتبوت": "ieeU.logger.Logger.log_output",
    "ي_U_لوجير_لوجير_سجل_بدء": "ieeU.logger.Logger.log_start",
    "ي_U_لوجير_لوجير_سجل_بروجريس": "ieeU.logger.Logger.log_progress",
    "ي_U_لوجير_لوجير_سجل_خطأ": "ieeU.logger.Logger.log_error",
    "ي_U_لوجير_لوجير_سجل_سوماري": "ieeU.logger.Logger.log_summary",
    "ي_U_لوجير_لوجير_سجل_ملف_معلومات": "ieeU.logger.Logger.log_file_info",
    "ي_U_مينيرو_مينير_U_كلينت": "ieeU.mineru.MinerUClient",
    "ي_U_مينيرو_مينير_U_كلينت_بارس_بدف": "ieeU.mineru.MinerUClient.parse_pdf",
    "ي_U_يكستراكتور_يماج_ريفيرينك": "ieeU.extractor.ImageReference",
    "ي_U_يكستراكتور_يماج_يكستراكتور": "ieeU.extractor.ImageExtractor",
    "ي_U_يكستراكتور_يماج_يكستراكتور_جد_ماركدون_فيليس": "ieeU.extractor.ImageExtractor.find_markdown_files",
    "ي_U_يكستراكتور_يماج_يكستراكتور_جلب_يماج_باثس_فروم_ريفيرينسيس": "ieeU.extractor.ImageExtractor.get_image_paths_from_references",
    "ي_U_يكستراكتور_يماج_يكستراكتور_ريبلاك_يماجيس": "ieeU.extractor.ImageExtractor.replace_images",
    "ي_U_يكستراكتور_يماج_يكستراكتور_يكستراكت_يماج_ريفيرينسيس": "ieeU.extractor.ImageExtractor.extract_image_references",
}

IEEU_CONSTS = {
    "ي_U_إعداد_افتراضي_MAX_كونكورينسي": "ieeU.config.DEFAULT_MAX_CONCURRENCY",
    "ي_U_إعداد_افتراضي_إعداد_DIR": "ieeU.config.DEFAULT_CONFIG_DIR",
    "ي_U_إعداد_افتراضي_إعداد_FILE": "ieeU.config.DEFAULT_CONFIG_FILE",
    "ي_U_إعداد_افتراضي_ريتريس": "ieeU.config.DEFAULT_RETRIES",
    "ي_U_إعداد_افتراضي_مهلة": "ieeU.config.DEFAULT_TIMEOUT",
    "ي_U_بروسيسور_افتراضي_BATCH_SIZE": "ieeU.processor.DEFAULT_BATCH_SIZE",
    "ي_U_بروسيسور_اوتبوت_سوفيكس": "ieeU.processor.OUTPUT_SUFFIX",
    "ي_U_فلم_افتراضي_BATCH_SIZE": "ieeU.vlm.DEFAULT_BATCH_SIZE",
    "ي_U_فلم_برومبت_تيمبلات": "ieeU.vlm.PROMPT_TEMPLATE",
    "ي_U_كونستانتس_افتراضي_BATCH_SIZE": "ieeU.constants.DEFAULT_BATCH_SIZE",
    "ي_U_كونستانتس_افتراضي_MAX_كونكورينسي": "ieeU.constants.DEFAULT_MAX_CONCURRENCY",
    "ي_U_كونستانتس_افتراضي_إعداد_DIR": "ieeU.constants.DEFAULT_CONFIG_DIR",
    "ي_U_كونستانتس_افتراضي_إعداد_FILE": "ieeU.constants.DEFAULT_CONFIG_FILE",
    "ي_U_كونستانتس_افتراضي_ريتريس": "ieeU.constants.DEFAULT_RETRIES",
    "ي_U_كونستانتس_افتراضي_مهلة": "ieeU.constants.DEFAULT_TIMEOUT",
    "ي_U_كونستانتس_اوتبوت_سوفيكس": "ieeU.constants.OUTPUT_SUFFIX",
    "ي_U_كونستانتس_برومبت_تيمبلات": "ieeU.constants.PROMPT_TEMPLATE",
    "ي_U_مينيرو_مينير_U_كلينت_BASE_URL": "ieeU.mineru.MinerUClient.BASE_URL",
}

IMPORT_MODULES = ['ieeU', 'ieeU.cli', 'ieeU.config', 'ieeU.constants', 'ieeU.extractor', 'ieeU.logger', 'ieeU.mineru', 'ieeU.processor', 'ieeU.vlm']
IMPORT_CHECK = r"(?<![\w.])(?:ieeU)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IEEU_HELP = [
    "# ieeu - مكتبة ieeU للغة APL",
]

_IEEU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ieeu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IEEU_CONSTS:
        return IEEU_CONSTS[word]
    if word in IEEU_FUNCS:
        return IEEU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IEEU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IEEU_TOKEN.sub(_ieeu_replace, text)
