Last updated: 2026-12-06

# مكتبة arcp للغة APL

مكتبة arcp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `arcp`.

## التثبيت

```
عمار مكتبة تحميل arcp
```

أو من داخل مشروعك:

```apl
استورد arcp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `arcp`، فلازم تكون متسطبة:

```
pip install arcp
```

## الكلمات اللي بتضيفها

**17 عنصراً عربياً** (الدوال: 12، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اركب_بارس_ARCP_بارس_نتيجة` | `arcp.parse.ARCPParseResult` | دالة |
| `اركب_بارس_ARCP_بارس_نتيجة_ني_وري` | `arcp.parse.ARCPParseResult.ni_uri` | دالة |
| `اركب_بارس_ARCP_بارس_نتيجة_ني_ويل_كنون` | `arcp.parse.ARCPParseResult.ni_well_known` | دالة |
| `اركب_بارس_ARCP_بارس_نتيجة_نيه_وري` | `arcp.parse.ARCPParseResult.nih_uri` | دالة |
| `اركب_بارس_بارس_اركب` | `arcp.parse.parse_arcp` | دالة |
| `اركب_بارس_هل_اركب_وري` | `arcp.parse.is_arcp_uri` | دالة |
| `اركب_بارس_ورلبارس` | `arcp.parse.urlparse` | دالة |
| `اركب_جينيرات_اركب_اسم` | `arcp.generate.arcp_name` | دالة |
| `اركب_جينيرات_اركب_عشوائي` | `arcp.generate.arcp_random` | دالة |
| `اركب_جينيرات_اركب_لوكاتيون` | `arcp.generate.arcp_location` | دالة |
| `اركب_جينيرات_اركب_هاش` | `arcp.generate.arcp_hash` | دالة |
| `اركب_جينيرات_اركب_ويد` | `arcp.generate.arcp_uuid` | دالة |
| `اركب_ARCP` | `arcp.ARCP` | ثابت |
| `اركب_NI` | `arcp.NI` | ثابت |
| `اركب_NIH` | `arcp.NIH` | ثابت |
| `اركب_بارس_ستشيم` | `arcp.parse.SCHEME` | ثابت |
| `اركب_جينيرات_ستشيم` | `arcp.generate.SCHEME` | ثابت |
