# مكتبة element_iot_api للغة APL

مكتبة element للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `element`.

## التثبيت

```
عمار مكتبة تحميل element_iot_api
```

أو من داخل مشروعك:

```apl
استورد element
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `element`، فلازم تكون متسطبة:

```
pip install element-iot-api
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 35، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يليمينت_بارسيرس_ATM_41_ميسوريمينت` | `element.parsers.ATM41Measurement` | دالة |
| `يليمينت_بارسيرس_BLG_ميسوريمينت` | `element.parsers.BLGMeasurement` | دالة |
| `يليمينت_بارسيرس_SHT_35_ميسوريمينت` | `element.parsers.SHT35Measurement` | دالة |
| `يليمينت_بارسيرس_بارام_ريدينج` | `element.parsers.ParamReading` | دالة |
| `يليمينت_بارسيرس_ديكود_ATM41` | `element.parsers.decode_ATM41` | دالة |
| `يليمينت_بارسيرس_ديكود_BLG` | `element.parsers.decode_BLG` | دالة |
| `يليمينت_بارسيرس_ديكود_STH35` | `element.parsers.decode_STH35` | دالة |
| `يليمينت_بارسيرس_سينسور_كونتينير` | `element.parsers.SensorContainer` | دالة |
| `يليمينت_ستشيماس_ATM_41_بيانات` | `element.schemas.ATM41Data` | دالة |
| `يليمينت_ستشيماس_BLG_بيانات` | `element.schemas.BLGData` | دالة |
| `يليمينت_ستشيماس_SHT_35_بيانات` | `element.schemas.SHT35Data` | دالة |
| `يليمينت_ستشيماس_إحصاءات` | `element.schemas.Stats` | دالة |
| `يليمينت_ستشيماس_ابي_ريتورن` | `element.schemas.ApiReturn` | دالة |
| `يليمينت_ستشيماس_باكيت` | `element.schemas.Packet` | دالة |
| `يليمينت_ستشيماس_باكيت_ينتيرفال` | `element.schemas.PacketInterval` | دالة |
| `يليمينت_ستشيماس_جاتيوي_إحصاءات` | `element.schemas.GatewayStats` | دالة |
| `يليمينت_ستشيماس_ديفيك` | `element.schemas.Device` | دالة |
| `يليمينت_ستشيماس_ريجيون_ميتا` | `element.schemas.RegionMeta` | دالة |
| `يليمينت_ستشيماس_ريدينج` | `element.schemas.Reading` | دالة |
| `يليمينت_ستشيماس_سيسيون_كونتيكست` | `element.schemas.SessionContext` | دالة |
| `يليمينت_ستشيماس_فولدير` | `element.schemas.Folder` | دالة |
| `يليمينت_ستشيماس_لوكاتيون` | `element.schemas.Location` | دالة |
| `يليمينت_ستشيماس_ميتا` | `element.schemas.Meta` | دالة |
| `يليمينت_ستشيماس_وبتس` | `element.schemas.Opts` | دالة |
| `يليمينت_ستشيماس_ينتيرفاك` | `element.schemas.Interface` | دالة |
| `يليمينت_يليمينت_ابي_يليمينت_ابي` | `element.element_api.ElementApi` | دالة |
| `يليمينت_يليمينت_ابي_يليمينت_ابي_ادريس_فروم_ديسينتلاب_يد` | `element.element_api.ElementApi.address_from_decentlab_id` | دالة |
| `يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_باكيتس` | `element.element_api.ElementApi.get_packets` | دالة |
| `يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_ديفيسيس` | `element.element_api.ElementApi.get_devices` | دالة |
| `يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_ديفيك` | `element.element_api.ElementApi.get_device` | دالة |
| `يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_ديفيك_ادريسيس` | `element.element_api.ElementApi.get_device_addresses` | دالة |
| `يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_ريدينجس` | `element.element_api.ElementApi.get_readings` | دالة |
| `يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_فولدير_سلوجس` | `element.element_api.ElementApi.get_folder_slugs` | دالة |
| `يليمينت_يليمينت_ابي_يليمينت_ابي_جلب_فولديرس` | `element.element_api.ElementApi.get_folders` | دالة |
| `يليمينت_يليمينت_ابي_يليمينت_ابي_ديسينتلاب_يد_فروم_ادريس` | `element.element_api.ElementApi.decentlab_id_from_address` | دالة |
