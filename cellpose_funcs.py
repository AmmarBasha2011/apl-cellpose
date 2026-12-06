"""مولّد تلقائياً — مكتبة cellpose لـ APL.

مكتبة cellpose للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cellpose، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CELLPOSE_FUNCS = {
    "سيلبوس_بلوت_اوتلين_عرض": "cellpose.plot.outline_view",
    "سيلبوس_بلوت_دكس_إلى_سيرك": "cellpose.plot.dx_to_circ",
    "سيلبوس_بلوت_ديسك": "cellpose.plot.disk",
    "سيلبوس_بلوت_شو_سيجمينتاتيون": "cellpose.plot.show_segmentation",
    "سيلبوس_بلوت_ماسك_رجب": "cellpose.plot.mask_rgb",
    "سيلبوس_بلوت_ماسك_وفيرلي": "cellpose.plot.mask_overlay",
    "سيلبوس_بلوت_يماج_إلى_رجب": "cellpose.plot.image_to_rgb",
    "سيلبوس_بلوت_ينتيريستينج_باتش": "cellpose.plot.interesting_patch",
    "سيلبوس_ترانسفورمس_جاوسيان_كيرنيل": "cellpose.transforms.gaussian_kernel",
    "سيلبوس_ترانسفورمس_جلب_حشو_يكس": "cellpose.transforms.get_pad_yx",
    "سيلبوس_ترانسفورمس_حشو_يماج_ND": "cellpose.transforms.pad_image_ND",
    "سيلبوس_ترانسفورمس_ريسيز_ساف": "cellpose.transforms.resize_safe",
    "سيلبوس_ترانسفورمس_ريسيز_يماج": "cellpose.transforms.resize_image",
    "سيلبوس_ترانسفورمس_ريسيز_يماج_3_د": "cellpose.transforms.resize_image_3d",
    "سيلبوس_ترانسفورمس_سموث_شاربين_يمج": "cellpose.transforms.smooth_sharpen_img",
    "سيلبوس_ترانسفورمس_عشوائي_دوّر_اند_ريسيز": "cellpose.transforms.random_rotate_and_resize",
    "سيلبوس_ترانسفورمس_كونفيرت_يماج": "cellpose.transforms.convert_image",
    "سيلبوس_ترانسفورمس_ماك_تيليس": "cellpose.transforms.make_tiles",
    "سيلبوس_ترانسفورمس_متوسط_تيليس": "cellpose.transforms.average_tiles",
    "سيلبوس_ترانسفورمس_نورماليز_99": "cellpose.transforms.normalize99",
    "سيلبوس_ترانسفورمس_نورماليز_99_تيل": "cellpose.transforms.normalize99_tile",
    "سيلبوس_ترانسفورمس_نورماليز_يمج": "cellpose.transforms.normalize_img",
    "سيلبوس_ترانسفورمس_وناوجمينت_تيليس": "cellpose.transforms.unaugment_tiles",
    "سيلبوس_ترين_ترين_سيج": "cellpose.train.train_seg",
    "سيلبوس_ديناميكس_أقصى_بول_1_د": "cellpose.dynamics.max_pool1d",
    "سيلبوس_ديناميكس_أقصى_بول_ند": "cellpose.dynamics.max_pool_nd",
    "سيلبوس_ديناميكس_احذف_باد_فلو_ماسكس": "cellpose.dynamics.remove_bad_flow_masks",
    "سيلبوس_ديناميكس_جلب_سينتيرس": "cellpose.dynamics.get_centers",
    "سيلبوس_ديناميكس_جلب_ماسكس_تورتش": "cellpose.dynamics.get_masks_torch",
    "سيلبوس_ديناميكس_ريسيز_اند_كومبوت_ماسكس": "cellpose.dynamics.resize_and_compute_masks",
    "سيلبوس_ديناميكس_ستيبس_ينتيرب": "cellpose.dynamics.steps_interp",
    "سيلبوس_ديناميكس_سينتير_من_ماس": "cellpose.dynamics.center_of_mass",
    "سيلبوس_ديناميكس_فلو_خطأ": "cellpose.dynamics.flow_error",
    "سيلبوس_ديناميكس_فولو_فلوس": "cellpose.dynamics.follow_flows",
    "سيلبوس_ديناميكس_كومبوت_ماسكس": "cellpose.dynamics.compute_masks",
    "سيلبوس_ديناميكس_لابيلس_إلى_فلوس": "cellpose.dynamics.labels_to_flows",
    "سيلبوس_ديناميكس_ماسكس_إلى_فلوس_جبو": "cellpose.dynamics.masks_to_flows_gpu",
    "سيلبوس_ديناميكس_ماسكس_إلى_فلوس_جبو_3_د": "cellpose.dynamics.masks_to_flows_gpu_3d",
    "سيلبوس_دينويس_أضف_نويس": "cellpose.denoise.add_noise",
    "سيلبوس_دينويس_ديتيرمينيستيك": "cellpose.denoise.deterministic",
    "سيلبوس_دينويس_يمج_نورم": "cellpose.denoise.img_norm",
    "سيلبوس_فيت_CPSAM": "cellpose.vit.CPSAM",
    "سيلبوس_فيت_CPSAM_حمّل_بريترينيد": "cellpose.vit.CPSAM.load_pretrained",
    "سيلبوس_فيت_CPSAM_فوروارد": "cellpose.vit.CPSAM.forward",
    "سيلبوس_فيت_C_بنيت_بيو_يماج_IO": "cellpose.vit.CPnetBioImageIO",
    "سيلبوس_فيت_C_بنيت_بيو_يماج_IO_حمّل_حالة_قاموس": "cellpose.vit.CPnetBioImageIO.load_state_dict",
    "سيلبوس_فيت_C_بنيت_بيو_يماج_IO_حمّل_موديل": "cellpose.vit.CPnetBioImageIO.load_model",
    "سيلبوس_فيت_C_بنيت_بيو_يماج_IO_فوروارد": "cellpose.vit.CPnetBioImageIO.forward",
    "سيلبوس_فيت_أساس_موديل": "cellpose.vit.BaseModel",
    "سيلبوس_فيت_أساس_موديل_حمّل_موديل": "cellpose.vit.BaseModel.load_model",
    "سيلبوس_فيت_أساس_موديل_ساف_موديل": "cellpose.vit.BaseModel.save_model",
    "سيلبوس_فيت_كبدينو": "cellpose.vit.CPDINO",
    "سيلبوس_فيت_كبدينو_حمّل_بريترينيد": "cellpose.vit.CPDINO.load_pretrained",
    "سيلبوس_فيت_كبدينو_فوروارد": "cellpose.vit.CPDINO.forward",
    "سيلبوس_كلي_جلب_ارج_بارسير": "cellpose.cli.get_arg_parser",
    "سيلبوس_كور_اسيجن_ديفيك": "cellpose.core.assign_device",
    "سيلبوس_كور_شغّل_3D": "cellpose.core.run_3D",
    "سيلبوس_كور_شغّل_نيت": "cellpose.core.run_net",
    "سيلبوس_كور_وس_جبو": "cellpose.core.use_gpu",
    "سيلبوس_موديلس_جلب_باكبون": "cellpose.models.get_backbone",
    "سيلبوس_موديلس_جلب_وسير_موديلس": "cellpose.models.get_user_models",
    "سيلبوس_موديلس_ذاكرة_مؤقتة_موديل_مسار": "cellpose.models.cache_model_path",
    "سيلبوس_موديلس_سيلبوس_موديل": "cellpose.models.CellposeModel",
    "سيلبوس_موديلس_سيلبوس_موديل_يفال": "cellpose.models.CellposeModel.eval",
    "سيلبوس_ميتريكس_اجريجاتيد_جاكارد_فهرس": "cellpose.metrics.aggregated_jaccard_index",
    "سيلبوس_ميتريكس_باونداري_سكوريس": "cellpose.metrics.boundary_scores",
    "سيلبوس_ميتريكس_ماسك_ياوس": "cellpose.metrics.mask_ious",
    "سيلبوس_ميتريكس_متوسط_بريسيسيون": "cellpose.metrics.average_precision",
    "سيلبوس_وتيلس_احذف_يدج_ماسكس": "cellpose.utils.remove_edge_masks",
    "سيلبوس_وتيلس_اوتلينيس_قائمة": "cellpose.utils.outlines_list",
    "سيلبوس_وتيلس_اوتلينيس_قائمة_سينجل": "cellpose.utils.outlines_list_single",
    "سيلبوس_وتيلس_اوتلينيس_قائمة_مولتي": "cellpose.utils.outlines_list_multi",
    "سيلبوس_وتيلس_تقدم_إلى_لوجير": "cellpose.utils.TqdmToLogger",
    "سيلبوس_وتيلس_تقدم_إلى_لوجير_اكتب": "cellpose.utils.TqdmToLogger.write",
    "سيلبوس_وتيلس_تقدم_إلى_لوجير_فلوش": "cellpose.utils.TqdmToLogger.flush",
    "سيلبوس_وتيلس_جلب_اوتلين_مولتي": "cellpose.utils.get_outline_multi",
    "سيلبوس_وتيلس_جلب_بيريميتير": "cellpose.utils.get_perimeter",
    "سيلبوس_وتيلس_جلب_ماسك_إحصاءات": "cellpose.utils.get_mask_stats",
    "سيلبوس_وتيلس_جلب_ماسك_بيريميتيرس": "cellpose.utils.get_mask_perimeters",
    "سيلبوس_وتيلس_جلب_ماسك_كومباكتنيس": "cellpose.utils.get_mask_compactness",
    "سيلبوس_وتيلس_جلب_ماسكس_ونيت": "cellpose.utils.get_masks_unet",
    "سيلبوس_وتيلس_حجم_ديستريبوتيون": "cellpose.utils.size_distribution",
    "سيلبوس_وتيلس_دونلود_ورل_إلى_ملف": "cellpose.utils.download_url_to_file",
    "سيلبوس_وتيلس_دياميتيرس": "cellpose.utils.diameters",
    "سيلبوس_وتيلس_ديستانك_إلى_باونداري": "cellpose.utils.distance_to_boundary",
    "سيلبوس_وتيلس_ديلات_ماسكس": "cellpose.utils.dilate_masks",
    "سيلبوس_وتيلس_راديوس_ديستريبوتيون": "cellpose.utils.radius_distribution",
    "سيلبوس_وتيلس_رجب_إلى_هسف": "cellpose.utils.rgb_to_hsv",
    "سيلبوس_وتيلس_ستيتش_3_D": "cellpose.utils.stitch3D",
    "سيلبوس_وتيلس_سيركل_ماسك": "cellpose.utils.circleMask",
    "سيلبوس_وتيلس_فيل_هوليس_اند_احذف_سمال_ماسكس": "cellpose.utils.fill_holes_and_remove_small_masks",
    "سيلبوس_وتيلس_ماسكس_إلى_اوتلينيس": "cellpose.utils.masks_to_outlines",
    "سيلبوس_وتيلس_ماسكس_إلى_يدجيس": "cellpose.utils.masks_to_edges",
    "سيلبوس_وتيلس_هسف_إلى_رجب": "cellpose.utils.hsv_to_rgb",
    "سيلبوس_يو_أضف_موديل": "cellpose.io.add_model",
    "سيلبوس_يو_احذف_موديل": "cellpose.io.remove_model",
    "سيلبوس_يو_اوتلينيس_إلى_نص": "cellpose.io.outlines_to_text",
    "سيلبوس_يو_تشيك_دير": "cellpose.io.check_dir",
    "سيلبوس_يو_جلب_لابيل_فيليس": "cellpose.io.get_label_files",
    "سيلبوس_يو_جلب_يماج_فيليس": "cellpose.io.get_image_files",
    "سيلبوس_يو_حمّل_ترين_تيست_بيانات": "cellpose.io.load_train_test_data",
    "سيلبوس_يو_حمّل_داكس": "cellpose.io.load_dax",
    "سيلبوس_يو_حمّل_يماجيس_لابيلس": "cellpose.io.load_images_labels",
    "سيلبوس_يو_ساف_إلى_بنج": "cellpose.io.save_to_png",
    "سيلبوس_يو_ساف_رويس": "cellpose.io.save_rois",
    "سيلبوس_يو_ساف_ماسكس": "cellpose.io.save_masks",
    "سيلبوس_يو_لوجير_سيتوب": "cellpose.io.logger_setup",
    "سيلبوس_يو_ماسكس_فلوس_إلى_سيج": "cellpose.io.masks_flows_to_seg",
    "سيلبوس_يو_يمريد": "cellpose.io.imread",
    "سيلبوس_يو_يمريد_2D": "cellpose.io.imread_2D",
    "سيلبوس_يو_يمريد_3D": "cellpose.io.imread_3D",
    "سيلبوس_يو_يمساف": "cellpose.io.imsave",
}

CELLPOSE_CONSTS = {
    "سيلبوس_بلوت_سكيماج_ينابليد": "cellpose.plot.SKIMAGE_ENABLED",
    "سيلبوس_بلوت_ماتبلوتليب_ينابليد": "cellpose.plot.MATPLOTLIB_ENABLED",
    "سيلبوس_كور_TORCH_ينابليد": "cellpose.core.TORCH_ENABLED",
    "سيلبوس_موديلس_MODEL_LIST_PATH": "cellpose.models.MODEL_LIST_PATH",
    "سيلبوس_وتيلس_سكيماج_ينابليد": "cellpose.utils.SKIMAGE_ENABLED",
    "سيلبوس_يو_GUI": "cellpose.io.GUI",
    "سيلبوس_يو_ND2": "cellpose.io.ND2",
    "سيلبوس_يو_NRRD": "cellpose.io.NRRD",
    "سيلبوس_يو_سيرفير_وبلود": "cellpose.io.SERVER_UPLOAD",
    "سيلبوس_يو_ماتبلوتليب": "cellpose.io.MATPLOTLIB",
}

IMPORT_MODULES = ['cellpose', 'cellpose.cli', 'cellpose.core', 'cellpose.denoise', 'cellpose.dynamics', 'cellpose.io', 'cellpose.metrics', 'cellpose.models', 'cellpose.plot', 'cellpose.train', 'cellpose.transforms', 'cellpose.utils', 'cellpose.vit']
IMPORT_CHECK = r"(?<![\w.])(?:cellpose)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CELLPOSE_HELP = [
    "# cellpose - مكتبة cellpose للغة APL",
]

_CELLPOSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cellpose_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CELLPOSE_CONSTS:
        return CELLPOSE_CONSTS[word]
    if word in CELLPOSE_FUNCS:
        return CELLPOSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CELLPOSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CELLPOSE_TOKEN.sub(_cellpose_replace, text)
