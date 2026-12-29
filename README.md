Last updated: 2026-12-06

# مكتبة pygeocodio للغة APL

مكتبة geocodio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `geocodio`.

## التثبيت

```
عمار مكتبة تحميل pygeocodio
```

أو من داخل مشروعك:

```apl
استورد geocodio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `geocodio`، فلازم تكون متسطبة:

```
pip install pygeocodio
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 23، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيوكوديو_بيانات_ادريس` | `geocodio.data.Address` | دالة |
| `جيوكوديو_بيانات_لوكاتيون` | `geocodio.data.Location` | دالة |
| `جيوكوديو_بيانات_لوكاتيون_كوليكتيون` | `geocodio.data.LocationCollection` | دالة |
| `جيوكوديو_بيانات_لوكاتيون_كوليكتيون_جلب` | `geocodio.data.LocationCollection.get` | دالة |
| `جيوكوديو_بيانات_لوكاتيون_كوليكتيون_قاموس` | `geocodio.data.LocationCollectionDict` | دالة |
| `جيوكوديو_بيانات_لوكاتيون_كوليكتيون_قاموس_جلب` | `geocodio.data.LocationCollectionDict.get` | دالة |
| `جيوكوديو_بيانات_لوكاتيون_كوليكتيون_وتيلس` | `geocodio.data.LocationCollectionUtils` | دالة |
| `جيوكوديو_بيانات_لوكاتيون_كوليكتيون_وتيلس_جلب_لوكوب_مفتاح` | `geocodio.data.LocationCollectionUtils.get_lookup_key` | دالة |
| `جيوكوديو_بيانات_لوكاتيون_كوليكتيون_وتيلس_يكستراكت_كوردس_مفتاح` | `geocodio.data.LocationCollectionUtils.extract_coords_key` | دالة |
| `جيوكوديو_كلينت_جسون_بوينتس` | `geocodio.client.json_points` | دالة |
| `جيوكوديو_كلينت_جيوكوديو_كلينت` | `geocodio.client.GeocodioClient` | دالة |
| `جيوكوديو_كلينت_جيوكوديو_كلينت_اعكس` | `geocodio.client.GeocodioClient.reverse` | دالة |
| `جيوكوديو_كلينت_جيوكوديو_كلينت_اعكس_بوينت` | `geocodio.client.GeocodioClient.reverse_point` | دالة |
| `جيوكوديو_كلينت_جيوكوديو_كلينت_باتش_اعكس` | `geocodio.client.GeocodioClient.batch_reverse` | دالة |
| `جيوكوديو_كلينت_جيوكوديو_كلينت_باتش_جيوكود` | `geocodio.client.GeocodioClient.batch_geocode` | دالة |
| `جيوكوديو_كلينت_جيوكوديو_كلينت_بارس` | `geocodio.client.GeocodioClient.parse` | دالة |
| `جيوكوديو_كلينت_جيوكوديو_كلينت_جيوكود` | `geocodio.client.GeocodioClient.geocode` | دالة |
| `جيوكوديو_كلينت_جيوكوديو_كلينت_جيوكود_ادريس` | `geocodio.client.GeocodioClient.geocode_address` | دالة |
| `جيوكوديو_كلينت_خطأ_ريسبونس` | `geocodio.client.error_response` | دالة |
| `جيوكوديو_يكسيبتيونس_جيوكوديو_اوث_خطأ` | `geocodio.exceptions.GeocodioAuthError` | دالة |
| `جيوكوديو_يكسيبتيونس_جيوكوديو_بيانات_خطأ` | `geocodio.exceptions.GeocodioDataError` | دالة |
| `جيوكوديو_يكسيبتيونس_جيوكوديو_خطأ` | `geocodio.exceptions.GeocodioError` | دالة |
| `جيوكوديو_يكسيبتيونس_جيوكوديو_سيرفير_خطأ` | `geocodio.exceptions.GeocodioServerError` | دالة |
| `جيوكوديو_كلينت_افتراضي_API_فيرسيون` | `geocodio.client.DEFAULT_API_VERSION` | ثابت |
