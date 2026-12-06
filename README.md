# مكتبة rtmlib للغة APL

مكتبة rtmlib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rtmlib`.

## التثبيت

```
عمار مكتبة تحميل rtmlib
```

أو من داخل مشروعك:

```apl
استورد rtmlib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rtmlib`، فلازم تكون متسطبة:

```
pip install rtmlib
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 62، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رتمليب_تولس_أساس_أساس_تول` | `rtmlib.tools.base.BaseTool` | دالة |
| `رتمليب_تولس_أساس_أساس_تول_ينفيرينك` | `rtmlib.tools.base.BaseTool.inference` | دالة |
| `رتمليب_تولس_أساس_تشيك_مبس_سوبورت` | `rtmlib.tools.base.check_mps_support` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_بر_بروسيسينجس_بوكس_كسيكسي_2_كس` | `rtmlib.tools.pose_estimation.pre_processings.bbox_xyxy2cs` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_بر_بروسيسينجس_توب_دون_افين` | `rtmlib.tools.pose_estimation.pre_processings.top_down_affine` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_بر_بروسيسينجس_جلب_وارب_ماتريكس` | `rtmlib.tools.pose_estimation.pre_processings.get_warp_matrix` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_بوست_بروسيسينجس_بوست_دارك_ودب` | `rtmlib.tools.pose_estimation.post_processings.post_dark_udp` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_بوست_بروسيسينجس_جلب_سيمك_ماكسيموم` | `rtmlib.tools.pose_estimation.post_processings.get_simcc_maximum` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_بوست_بروسيسينجس_جلب_سيمك_ماكسيموم_3_د` | `rtmlib.tools.pose_estimation.post_processings.get_simcc_maximum3d` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_بوست_بروسيسينجس_كونفيرت_كوكو_إلى_وبينبوس` | `rtmlib.tools.pose_estimation.post_processings.convert_coco_to_openpose` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_رتمبوس_3_د_RTM_بوس_3_د` | `rtmlib.tools.pose_estimation.rtmpose3d.RTMPose3d` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_رتمبوس_3_د_RTM_بوس_3_د_بريبروسيس` | `rtmlib.tools.pose_estimation.rtmpose3d.RTMPose3d.preprocess` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_رتمبوس_3_د_RTM_بوس_3_د_بوستبروسيس` | `rtmlib.tools.pose_estimation.rtmpose3d.RTMPose3d.postprocess` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_رتمبوس_RTM_بوس` | `rtmlib.tools.pose_estimation.rtmpose.RTMPose` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_رتمبوس_RTM_بوس_بريبروسيس` | `rtmlib.tools.pose_estimation.rtmpose.RTMPose.preprocess` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_رتمبوس_RTM_بوس_بوستبروسيس` | `rtmlib.tools.pose_estimation.rtmpose.RTMPose.postprocess` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_رتمو_RTMO` | `rtmlib.tools.pose_estimation.rtmo.RTMO` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_رتمو_RTMO_بريبروسيس` | `rtmlib.tools.pose_estimation.rtmo.RTMO.preprocess` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_رتمو_RTMO_بوستبروسيس` | `rtmlib.tools.pose_estimation.rtmo.RTMO.postprocess` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_فيتبوس_في_T_بوس` | `rtmlib.tools.pose_estimation.vitpose.ViTPose` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_فيتبوس_في_T_بوس_بريبروسيس` | `rtmlib.tools.pose_estimation.vitpose.ViTPose.preprocess` | دالة |
| `رتمليب_تولس_بوس_يستيماتيون_فيتبوس_في_T_بوس_بوستبروسيس` | `rtmlib.tools.pose_estimation.vitpose.ViTPose.postprocess` | دالة |
| `رتمليب_تولس_سولوتيون_انيمال_انيمال` | `rtmlib.tools.solution.animal.Animal` | دالة |
| `رتمليب_تولس_سولوتيون_بودي_بودي` | `rtmlib.tools.solution.body.Body` | دالة |
| `رتمليب_تولس_سولوتيون_بودي_ويث_فيت_بودي_ويث_فيت` | `rtmlib.tools.solution.body_with_feet.BodyWithFeet` | دالة |
| `رتمليب_تولس_سولوتيون_بوس_تراكير_بوس_إلى_بوكس` | `rtmlib.tools.solution.pose_tracker.pose_to_bbox` | دالة |
| `رتمليب_تولس_سولوتيون_بوس_تراكير_بوس_تراكير` | `rtmlib.tools.solution.pose_tracker.PoseTracker` | دالة |
| `رتمليب_تولس_سولوتيون_بوس_تراكير_بوس_تراكير_تراك_حسب_ياو` | `rtmlib.tools.solution.pose_tracker.PoseTracker.track_by_iou` | دالة |
| `رتمليب_تولس_سولوتيون_بوس_تراكير_بوس_تراكير_ريسيت` | `rtmlib.tools.solution.pose_tracker.PoseTracker.reset` | دالة |
| `رتمليب_تولس_سولوتيون_بوس_تراكير_كومبوت_ياو` | `rtmlib.tools.solution.pose_tracker.compute_iou` | دالة |
| `رتمليب_تولس_سولوتيون_كوستوم_كوستوم` | `rtmlib.tools.solution.custom.Custom` | دالة |
| `رتمليب_تولس_سولوتيون_هاند_هاند` | `rtmlib.tools.solution.hand.Hand` | دالة |
| `رتمليب_تولس_سولوتيون_وتيلس_أنواع_بودي_نتيجة` | `rtmlib.tools.solution.utils.types.BodyResult` | دالة |
| `رتمليب_تولس_سولوتيون_وتيلس_أنواع_بوس_نتيجة` | `rtmlib.tools.solution.utils.types.PoseResult` | دالة |
| `رتمليب_تولس_سولوتيون_وتيلس_أنواع_كيبوينت` | `rtmlib.tools.solution.utils.types.Keypoint` | دالة |
| `رتمليب_تولس_سولوتيون_وهوليبودي_3_د_وهوليبودي_3_د` | `rtmlib.tools.solution.wholebody3d.Wholebody3d` | دالة |
| `رتمليب_تولس_سولوتيون_وهوليبودي_وهوليبودي` | `rtmlib.tools.solution.wholebody.Wholebody` | دالة |
| `رتمليب_تولس_سولوتيون_وهوليبودي_وهوليبودي_فورمات_نتيجة` | `rtmlib.tools.solution.wholebody.Wholebody.format_result` | دالة |
| `رتمليب_تولس_ملف_جلب_ميرور_ورل` | `rtmlib.tools.file.get_mirror_url` | دالة |
| `رتمليب_تولس_ملف_دونلود_تشيكبوينت` | `rtmlib.tools.file.download_checkpoint` | دالة |
| `رتمليب_تولس_ملف_دونلود_ورل_إلى_ملف` | `rtmlib.tools.file.download_url_to_file` | دالة |
| `رتمليب_تولس_ملف_يكستراكت_اضمم` | `rtmlib.tools.file.extract_zip` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_بوست_بروسيسينجس_مولتيكلاس_نمس` | `rtmlib.tools.object_detection.post_processings.multiclass_nms` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_بوست_بروسيسينجس_نمس` | `rtmlib.tools.object_detection.post_processings.nms` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_رتمديت_RTM_ديت` | `rtmlib.tools.object_detection.rtmdet.RTMDet` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_رتمديت_RTM_ديت_بريبروسيس` | `rtmlib.tools.object_detection.rtmdet.RTMDet.preprocess` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_رتمديت_RTM_ديت_بوستبروسيس` | `rtmlib.tools.object_detection.rtmdet.RTMDet.postprocess` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_رفديتر_بوكس_كسيوه_إلى_كسيكسي` | `rtmlib.tools.object_detection.rfdetr.bbox_cxcywh_to_xyxy` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_رفديتر_رفديتر` | `rtmlib.tools.object_detection.rfdetr.RFDETR` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_رفديتر_رفديتر_بريبروسيس` | `rtmlib.tools.object_detection.rfdetr.RFDETR.preprocess` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_رفديتر_رفديتر_بوستبروسيس` | `rtmlib.tools.object_detection.rfdetr.RFDETR.postprocess` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_رفديتر_سيجمويد` | `rtmlib.tools.object_detection.rfdetr.sigmoid` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_يولوكس_YOLOX` | `rtmlib.tools.object_detection.yolox.YOLOX` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_يولوكس_YOLOX_بريبروسيس` | `rtmlib.tools.object_detection.yolox.YOLOX.preprocess` | دالة |
| `رتمليب_تولس_وبجيكت_ديتيكتيون_يولوكس_YOLOX_بوستبروسيس` | `rtmlib.tools.object_detection.yolox.YOLOX.postprocess` | دالة |
| `رتمليب_فيرسيون_بارس_فيرسيون_معلومات` | `rtmlib.version.parse_version_info` | دالة |
| `رتمليب_فيسواليزاتيون_دراو_دراو_بوكس` | `rtmlib.visualization.draw.draw_bbox` | دالة |
| `رتمليب_فيسواليزاتيون_دراو_دراو_بوليجونس` | `rtmlib.visualization.draw.draw_polygons` | دالة |
| `رتمليب_فيسواليزاتيون_دراو_دراو_سكيليتون` | `rtmlib.visualization.draw.draw_skeleton` | دالة |
| `رتمليب_فيسواليزاتيون_دراو_دراو_سيركليس` | `rtmlib.visualization.draw.draw_circles` | دالة |
| `رتمليب_فيسواليزاتيون_دراو_دراو_مبوس` | `rtmlib.visualization.draw.draw_mmpose` | دالة |
| `رتمليب_فيسواليزاتيون_دراو_دراو_وبينبوس` | `rtmlib.visualization.draw.draw_openpose` | دالة |
| `رتمليب_تولس_سولوتيون_بوس_تراكير_بوس_تراكير_MIN_AREA` | `rtmlib.tools.solution.pose_tracker.PoseTracker.MIN_AREA` | ثابت |
