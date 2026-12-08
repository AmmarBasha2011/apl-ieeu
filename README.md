# مكتبة ieeu للغة APL

مكتبة ieeU للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ieeU`.

## التثبيت

```
عمار مكتبة تحميل ieeu
```

أو من داخل مشروعك:

```apl
استورد ieeU
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ieeU`، فلازم تكون متسطبة:

```
pip install ieeU
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 29، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ي_U_إعداد_إعداد` | `ieeU.config.Config` | دالة |
| `ي_U_إعداد_إعداد_حمّل` | `ieeU.config.Config.load` | دالة |
| `ي_U_إعداد_إعداد_فاليدات` | `ieeU.config.Config.validate` | دالة |
| `ي_U_بروسيسور_بروسيس_نتيجة` | `ieeU.processor.ProcessResult` | دالة |
| `ي_U_بروسيسور_بروسيسور` | `ieeU.processor.Processor` | دالة |
| `ي_U_بروسيسور_بروسيسور_بروسيس_بدف` | `ieeU.processor.Processor.process_pdf` | دالة |
| `ي_U_بروسيسور_بروسيسور_بروسيس_ديريكتوري` | `ieeU.processor.Processor.process_directory` | دالة |
| `ي_U_فلم_API_خطأ_نوع` | `ieeU.vlm.APIErrorType` | دالة |
| `ي_U_فلم_VLM_كلينت` | `ieeU.vlm.VLMClient` | دالة |
| `ي_U_فلم_VLM_كلينت_ديسكريب_يماج` | `ieeU.vlm.VLMClient.describe_image` | دالة |
| `ي_U_فلم_VLM_كلينت_ديسكريب_يماجيس_باتش` | `ieeU.vlm.VLMClient.describe_images_batch` | دالة |
| `ي_U_فلم_VLM_كلينت_ديسكريب_يماجيس_باتش_سيمبل` | `ieeU.vlm.VLMClient.describe_images_batch_simple` | دالة |
| `ي_U_فلم_باتش_نتيجة` | `ieeU.vlm.BatchResult` | دالة |
| `ي_U_كلي_مين` | `ieeU.cli.main` | دالة |
| `ي_U_لوجير_لوجير` | `ieeU.logger.Logger` | دالة |
| `ي_U_لوجير_لوجير_سجل_اوتبوت` | `ieeU.logger.Logger.log_output` | دالة |
| `ي_U_لوجير_لوجير_سجل_بدء` | `ieeU.logger.Logger.log_start` | دالة |
| `ي_U_لوجير_لوجير_سجل_بروجريس` | `ieeU.logger.Logger.log_progress` | دالة |
| `ي_U_لوجير_لوجير_سجل_خطأ` | `ieeU.logger.Logger.log_error` | دالة |
| `ي_U_لوجير_لوجير_سجل_سوماري` | `ieeU.logger.Logger.log_summary` | دالة |
| `ي_U_لوجير_لوجير_سجل_ملف_معلومات` | `ieeU.logger.Logger.log_file_info` | دالة |
| `ي_U_مينيرو_مينير_U_كلينت` | `ieeU.mineru.MinerUClient` | دالة |
| `ي_U_مينيرو_مينير_U_كلينت_بارس_بدف` | `ieeU.mineru.MinerUClient.parse_pdf` | دالة |
| `ي_U_يكستراكتور_يماج_ريفيرينك` | `ieeU.extractor.ImageReference` | دالة |
| `ي_U_يكستراكتور_يماج_يكستراكتور` | `ieeU.extractor.ImageExtractor` | دالة |
| `ي_U_يكستراكتور_يماج_يكستراكتور_جد_ماركدون_فيليس` | `ieeU.extractor.ImageExtractor.find_markdown_files` | دالة |
| `ي_U_يكستراكتور_يماج_يكستراكتور_جلب_يماج_باثس_فروم_ريفيرينسيس` | `ieeU.extractor.ImageExtractor.get_image_paths_from_references` | دالة |
| `ي_U_يكستراكتور_يماج_يكستراكتور_ريبلاك_يماجيس` | `ieeU.extractor.ImageExtractor.replace_images` | دالة |
| `ي_U_يكستراكتور_يماج_يكستراكتور_يكستراكت_يماج_ريفيرينسيس` | `ieeU.extractor.ImageExtractor.extract_image_references` | دالة |
| `ي_U_إعداد_افتراضي_MAX_كونكورينسي` | `ieeU.config.DEFAULT_MAX_CONCURRENCY` | ثابت |
| `ي_U_إعداد_افتراضي_إعداد_DIR` | `ieeU.config.DEFAULT_CONFIG_DIR` | ثابت |
| `ي_U_إعداد_افتراضي_إعداد_FILE` | `ieeU.config.DEFAULT_CONFIG_FILE` | ثابت |
| `ي_U_إعداد_افتراضي_ريتريس` | `ieeU.config.DEFAULT_RETRIES` | ثابت |
| `ي_U_إعداد_افتراضي_مهلة` | `ieeU.config.DEFAULT_TIMEOUT` | ثابت |
| `ي_U_بروسيسور_افتراضي_BATCH_SIZE` | `ieeU.processor.DEFAULT_BATCH_SIZE` | ثابت |
| `ي_U_بروسيسور_اوتبوت_سوفيكس` | `ieeU.processor.OUTPUT_SUFFIX` | ثابت |
| `ي_U_فلم_افتراضي_BATCH_SIZE` | `ieeU.vlm.DEFAULT_BATCH_SIZE` | ثابت |
| `ي_U_فلم_برومبت_تيمبلات` | `ieeU.vlm.PROMPT_TEMPLATE` | ثابت |
| `ي_U_كونستانتس_افتراضي_BATCH_SIZE` | `ieeU.constants.DEFAULT_BATCH_SIZE` | ثابت |
| `ي_U_كونستانتس_افتراضي_MAX_كونكورينسي` | `ieeU.constants.DEFAULT_MAX_CONCURRENCY` | ثابت |
| `ي_U_كونستانتس_افتراضي_إعداد_DIR` | `ieeU.constants.DEFAULT_CONFIG_DIR` | ثابت |
| `ي_U_كونستانتس_افتراضي_إعداد_FILE` | `ieeU.constants.DEFAULT_CONFIG_FILE` | ثابت |
| `ي_U_كونستانتس_افتراضي_ريتريس` | `ieeU.constants.DEFAULT_RETRIES` | ثابت |
| `ي_U_كونستانتس_افتراضي_مهلة` | `ieeU.constants.DEFAULT_TIMEOUT` | ثابت |
| `ي_U_كونستانتس_اوتبوت_سوفيكس` | `ieeU.constants.OUTPUT_SUFFIX` | ثابت |
| `ي_U_كونستانتس_برومبت_تيمبلات` | `ieeU.constants.PROMPT_TEMPLATE` | ثابت |
| `ي_U_مينيرو_مينير_U_كلينت_BASE_URL` | `ieeU.mineru.MinerUClient.BASE_URL` | ثابت |
