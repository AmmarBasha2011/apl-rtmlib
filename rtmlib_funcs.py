"""مولّد تلقائياً — مكتبة rtmlib لـ APL.

مكتبة rtmlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rtmlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RTMLIB_FUNCS = {
    "رتمليب_تولس_أساس_أساس_تول": "rtmlib.tools.base.BaseTool",
    "رتمليب_تولس_أساس_أساس_تول_ينفيرينك": "rtmlib.tools.base.BaseTool.inference",
    "رتمليب_تولس_أساس_تشيك_مبس_سوبورت": "rtmlib.tools.base.check_mps_support",
    "رتمليب_تولس_بوس_يستيماتيون_بر_بروسيسينجس_بوكس_كسيكسي_2_كس": "rtmlib.tools.pose_estimation.pre_processings.bbox_xyxy2cs",
    "رتمليب_تولس_بوس_يستيماتيون_بر_بروسيسينجس_توب_دون_افين": "rtmlib.tools.pose_estimation.pre_processings.top_down_affine",
    "رتمليب_تولس_بوس_يستيماتيون_بر_بروسيسينجس_جلب_وارب_ماتريكس": "rtmlib.tools.pose_estimation.pre_processings.get_warp_matrix",
    "رتمليب_تولس_بوس_يستيماتيون_بوست_بروسيسينجس_بوست_دارك_ودب": "rtmlib.tools.pose_estimation.post_processings.post_dark_udp",
    "رتمليب_تولس_بوس_يستيماتيون_بوست_بروسيسينجس_جلب_سيمك_ماكسيموم": "rtmlib.tools.pose_estimation.post_processings.get_simcc_maximum",
    "رتمليب_تولس_بوس_يستيماتيون_بوست_بروسيسينجس_جلب_سيمك_ماكسيموم_3_د": "rtmlib.tools.pose_estimation.post_processings.get_simcc_maximum3d",
    "رتمليب_تولس_بوس_يستيماتيون_بوست_بروسيسينجس_كونفيرت_كوكو_إلى_وبينبوس": "rtmlib.tools.pose_estimation.post_processings.convert_coco_to_openpose",
    "رتمليب_تولس_بوس_يستيماتيون_رتمبوس_3_د_RTM_بوس_3_د": "rtmlib.tools.pose_estimation.rtmpose3d.RTMPose3d",
    "رتمليب_تولس_بوس_يستيماتيون_رتمبوس_3_د_RTM_بوس_3_د_بريبروسيس": "rtmlib.tools.pose_estimation.rtmpose3d.RTMPose3d.preprocess",
    "رتمليب_تولس_بوس_يستيماتيون_رتمبوس_3_د_RTM_بوس_3_د_بوستبروسيس": "rtmlib.tools.pose_estimation.rtmpose3d.RTMPose3d.postprocess",
    "رتمليب_تولس_بوس_يستيماتيون_رتمبوس_RTM_بوس": "rtmlib.tools.pose_estimation.rtmpose.RTMPose",
    "رتمليب_تولس_بوس_يستيماتيون_رتمبوس_RTM_بوس_بريبروسيس": "rtmlib.tools.pose_estimation.rtmpose.RTMPose.preprocess",
    "رتمليب_تولس_بوس_يستيماتيون_رتمبوس_RTM_بوس_بوستبروسيس": "rtmlib.tools.pose_estimation.rtmpose.RTMPose.postprocess",
    "رتمليب_تولس_بوس_يستيماتيون_رتمو_RTMO": "rtmlib.tools.pose_estimation.rtmo.RTMO",
    "رتمليب_تولس_بوس_يستيماتيون_رتمو_RTMO_بريبروسيس": "rtmlib.tools.pose_estimation.rtmo.RTMO.preprocess",
    "رتمليب_تولس_بوس_يستيماتيون_رتمو_RTMO_بوستبروسيس": "rtmlib.tools.pose_estimation.rtmo.RTMO.postprocess",
    "رتمليب_تولس_بوس_يستيماتيون_فيتبوس_في_T_بوس": "rtmlib.tools.pose_estimation.vitpose.ViTPose",
    "رتمليب_تولس_بوس_يستيماتيون_فيتبوس_في_T_بوس_بريبروسيس": "rtmlib.tools.pose_estimation.vitpose.ViTPose.preprocess",
    "رتمليب_تولس_بوس_يستيماتيون_فيتبوس_في_T_بوس_بوستبروسيس": "rtmlib.tools.pose_estimation.vitpose.ViTPose.postprocess",
    "رتمليب_تولس_سولوتيون_انيمال_انيمال": "rtmlib.tools.solution.animal.Animal",
    "رتمليب_تولس_سولوتيون_بودي_بودي": "rtmlib.tools.solution.body.Body",
    "رتمليب_تولس_سولوتيون_بودي_ويث_فيت_بودي_ويث_فيت": "rtmlib.tools.solution.body_with_feet.BodyWithFeet",
    "رتمليب_تولس_سولوتيون_بوس_تراكير_بوس_إلى_بوكس": "rtmlib.tools.solution.pose_tracker.pose_to_bbox",
    "رتمليب_تولس_سولوتيون_بوس_تراكير_بوس_تراكير": "rtmlib.tools.solution.pose_tracker.PoseTracker",
    "رتمليب_تولس_سولوتيون_بوس_تراكير_بوس_تراكير_تراك_حسب_ياو": "rtmlib.tools.solution.pose_tracker.PoseTracker.track_by_iou",
    "رتمليب_تولس_سولوتيون_بوس_تراكير_بوس_تراكير_ريسيت": "rtmlib.tools.solution.pose_tracker.PoseTracker.reset",
    "رتمليب_تولس_سولوتيون_بوس_تراكير_كومبوت_ياو": "rtmlib.tools.solution.pose_tracker.compute_iou",
    "رتمليب_تولس_سولوتيون_كوستوم_كوستوم": "rtmlib.tools.solution.custom.Custom",
    "رتمليب_تولس_سولوتيون_هاند_هاند": "rtmlib.tools.solution.hand.Hand",
    "رتمليب_تولس_سولوتيون_وتيلس_أنواع_بودي_نتيجة": "rtmlib.tools.solution.utils.types.BodyResult",
    "رتمليب_تولس_سولوتيون_وتيلس_أنواع_بوس_نتيجة": "rtmlib.tools.solution.utils.types.PoseResult",
    "رتمليب_تولس_سولوتيون_وتيلس_أنواع_كيبوينت": "rtmlib.tools.solution.utils.types.Keypoint",
    "رتمليب_تولس_سولوتيون_وهوليبودي_3_د_وهوليبودي_3_د": "rtmlib.tools.solution.wholebody3d.Wholebody3d",
    "رتمليب_تولس_سولوتيون_وهوليبودي_وهوليبودي": "rtmlib.tools.solution.wholebody.Wholebody",
    "رتمليب_تولس_سولوتيون_وهوليبودي_وهوليبودي_فورمات_نتيجة": "rtmlib.tools.solution.wholebody.Wholebody.format_result",
    "رتمليب_تولس_ملف_جلب_ميرور_ورل": "rtmlib.tools.file.get_mirror_url",
    "رتمليب_تولس_ملف_دونلود_تشيكبوينت": "rtmlib.tools.file.download_checkpoint",
    "رتمليب_تولس_ملف_دونلود_ورل_إلى_ملف": "rtmlib.tools.file.download_url_to_file",
    "رتمليب_تولس_ملف_يكستراكت_اضمم": "rtmlib.tools.file.extract_zip",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_بوست_بروسيسينجس_مولتيكلاس_نمس": "rtmlib.tools.object_detection.post_processings.multiclass_nms",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_بوست_بروسيسينجس_نمس": "rtmlib.tools.object_detection.post_processings.nms",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_رتمديت_RTM_ديت": "rtmlib.tools.object_detection.rtmdet.RTMDet",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_رتمديت_RTM_ديت_بريبروسيس": "rtmlib.tools.object_detection.rtmdet.RTMDet.preprocess",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_رتمديت_RTM_ديت_بوستبروسيس": "rtmlib.tools.object_detection.rtmdet.RTMDet.postprocess",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_رفديتر_بوكس_كسيوه_إلى_كسيكسي": "rtmlib.tools.object_detection.rfdetr.bbox_cxcywh_to_xyxy",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_رفديتر_رفديتر": "rtmlib.tools.object_detection.rfdetr.RFDETR",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_رفديتر_رفديتر_بريبروسيس": "rtmlib.tools.object_detection.rfdetr.RFDETR.preprocess",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_رفديتر_رفديتر_بوستبروسيس": "rtmlib.tools.object_detection.rfdetr.RFDETR.postprocess",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_رفديتر_سيجمويد": "rtmlib.tools.object_detection.rfdetr.sigmoid",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_يولوكس_YOLOX": "rtmlib.tools.object_detection.yolox.YOLOX",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_يولوكس_YOLOX_بريبروسيس": "rtmlib.tools.object_detection.yolox.YOLOX.preprocess",
    "رتمليب_تولس_وبجيكت_ديتيكتيون_يولوكس_YOLOX_بوستبروسيس": "rtmlib.tools.object_detection.yolox.YOLOX.postprocess",
    "رتمليب_فيرسيون_بارس_فيرسيون_معلومات": "rtmlib.version.parse_version_info",
    "رتمليب_فيسواليزاتيون_دراو_دراو_بوكس": "rtmlib.visualization.draw.draw_bbox",
    "رتمليب_فيسواليزاتيون_دراو_دراو_بوليجونس": "rtmlib.visualization.draw.draw_polygons",
    "رتمليب_فيسواليزاتيون_دراو_دراو_سكيليتون": "rtmlib.visualization.draw.draw_skeleton",
    "رتمليب_فيسواليزاتيون_دراو_دراو_سيركليس": "rtmlib.visualization.draw.draw_circles",
    "رتمليب_فيسواليزاتيون_دراو_دراو_مبوس": "rtmlib.visualization.draw.draw_mmpose",
    "رتمليب_فيسواليزاتيون_دراو_دراو_وبينبوس": "rtmlib.visualization.draw.draw_openpose",
}

RTMLIB_CONSTS = {
    "رتمليب_تولس_سولوتيون_بوس_تراكير_بوس_تراكير_MIN_AREA": "rtmlib.tools.solution.pose_tracker.PoseTracker.MIN_AREA",
}

IMPORT_MODULES = ['rtmlib', 'rtmlib.tools.base', 'rtmlib.tools.file', 'rtmlib.tools.object_detection.post_processings', 'rtmlib.tools.object_detection.rfdetr', 'rtmlib.tools.object_detection.rtmdet', 'rtmlib.tools.object_detection.yolox', 'rtmlib.tools.pose_estimation.post_processings', 'rtmlib.tools.pose_estimation.pre_processings', 'rtmlib.tools.pose_estimation.rtmo', 'rtmlib.tools.pose_estimation.rtmpose', 'rtmlib.tools.pose_estimation.rtmpose3d', 'rtmlib.tools.pose_estimation.vitpose', 'rtmlib.tools.solution.animal', 'rtmlib.tools.solution.body', 'rtmlib.tools.solution.body_with_feet', 'rtmlib.tools.solution.custom', 'rtmlib.tools.solution.hand', 'rtmlib.tools.solution.pose_tracker', 'rtmlib.tools.solution.utils.types', 'rtmlib.tools.solution.wholebody', 'rtmlib.tools.solution.wholebody3d', 'rtmlib.version', 'rtmlib.visualization.draw']
IMPORT_CHECK = r"(?<![\w.])(?:rtmlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RTMLIB_HELP = [
    "# rtmlib - مكتبة rtmlib للغة APL",
]

_RTMLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rtmlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RTMLIB_CONSTS:
        return RTMLIB_CONSTS[word]
    if word in RTMLIB_FUNCS:
        return RTMLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RTMLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RTMLIB_TOKEN.sub(_rtmlib_replace, text)
