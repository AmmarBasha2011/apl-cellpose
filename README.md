Last updated: 2026-12-06

# مكتبة cellpose للغة APL

مكتبة cellpose للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cellpose`.

## التثبيت

```
عمار مكتبة تحميل cellpose
```

أو من داخل مشروعك:

```apl
استورد cellpose
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cellpose`، فلازم تكون متسطبة:

```
pip install cellpose
```

## الكلمات اللي بتضيفها

**122 عنصراً عربياً** (الدوال: 112، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيلبوس_بلوت_اوتلين_عرض` | `cellpose.plot.outline_view` | دالة |
| `سيلبوس_بلوت_دكس_إلى_سيرك` | `cellpose.plot.dx_to_circ` | دالة |
| `سيلبوس_بلوت_ديسك` | `cellpose.plot.disk` | دالة |
| `سيلبوس_بلوت_شو_سيجمينتاتيون` | `cellpose.plot.show_segmentation` | دالة |
| `سيلبوس_بلوت_ماسك_رجب` | `cellpose.plot.mask_rgb` | دالة |
| `سيلبوس_بلوت_ماسك_وفيرلي` | `cellpose.plot.mask_overlay` | دالة |
| `سيلبوس_بلوت_يماج_إلى_رجب` | `cellpose.plot.image_to_rgb` | دالة |
| `سيلبوس_بلوت_ينتيريستينج_باتش` | `cellpose.plot.interesting_patch` | دالة |
| `سيلبوس_ترانسفورمس_جاوسيان_كيرنيل` | `cellpose.transforms.gaussian_kernel` | دالة |
| `سيلبوس_ترانسفورمس_جلب_حشو_يكس` | `cellpose.transforms.get_pad_yx` | دالة |
| `سيلبوس_ترانسفورمس_حشو_يماج_ND` | `cellpose.transforms.pad_image_ND` | دالة |
| `سيلبوس_ترانسفورمس_ريسيز_ساف` | `cellpose.transforms.resize_safe` | دالة |
| `سيلبوس_ترانسفورمس_ريسيز_يماج` | `cellpose.transforms.resize_image` | دالة |
| `سيلبوس_ترانسفورمس_ريسيز_يماج_3_د` | `cellpose.transforms.resize_image_3d` | دالة |
| `سيلبوس_ترانسفورمس_سموث_شاربين_يمج` | `cellpose.transforms.smooth_sharpen_img` | دالة |
| `سيلبوس_ترانسفورمس_عشوائي_دوّر_اند_ريسيز` | `cellpose.transforms.random_rotate_and_resize` | دالة |
| `سيلبوس_ترانسفورمس_كونفيرت_يماج` | `cellpose.transforms.convert_image` | دالة |
| `سيلبوس_ترانسفورمس_ماك_تيليس` | `cellpose.transforms.make_tiles` | دالة |
| `سيلبوس_ترانسفورمس_متوسط_تيليس` | `cellpose.transforms.average_tiles` | دالة |
| `سيلبوس_ترانسفورمس_نورماليز_99` | `cellpose.transforms.normalize99` | دالة |
| `سيلبوس_ترانسفورمس_نورماليز_99_تيل` | `cellpose.transforms.normalize99_tile` | دالة |
| `سيلبوس_ترانسفورمس_نورماليز_يمج` | `cellpose.transforms.normalize_img` | دالة |
| `سيلبوس_ترانسفورمس_وناوجمينت_تيليس` | `cellpose.transforms.unaugment_tiles` | دالة |
| `سيلبوس_ترين_ترين_سيج` | `cellpose.train.train_seg` | دالة |
| `سيلبوس_ديناميكس_أقصى_بول_1_د` | `cellpose.dynamics.max_pool1d` | دالة |
| `سيلبوس_ديناميكس_أقصى_بول_ند` | `cellpose.dynamics.max_pool_nd` | دالة |
| `سيلبوس_ديناميكس_احذف_باد_فلو_ماسكس` | `cellpose.dynamics.remove_bad_flow_masks` | دالة |
| `سيلبوس_ديناميكس_جلب_سينتيرس` | `cellpose.dynamics.get_centers` | دالة |
| `سيلبوس_ديناميكس_جلب_ماسكس_تورتش` | `cellpose.dynamics.get_masks_torch` | دالة |
| `سيلبوس_ديناميكس_ريسيز_اند_كومبوت_ماسكس` | `cellpose.dynamics.resize_and_compute_masks` | دالة |
| `سيلبوس_ديناميكس_ستيبس_ينتيرب` | `cellpose.dynamics.steps_interp` | دالة |
| `سيلبوس_ديناميكس_سينتير_من_ماس` | `cellpose.dynamics.center_of_mass` | دالة |
| `سيلبوس_ديناميكس_فلو_خطأ` | `cellpose.dynamics.flow_error` | دالة |
| `سيلبوس_ديناميكس_فولو_فلوس` | `cellpose.dynamics.follow_flows` | دالة |
| `سيلبوس_ديناميكس_كومبوت_ماسكس` | `cellpose.dynamics.compute_masks` | دالة |
| `سيلبوس_ديناميكس_لابيلس_إلى_فلوس` | `cellpose.dynamics.labels_to_flows` | دالة |
| `سيلبوس_ديناميكس_ماسكس_إلى_فلوس_جبو` | `cellpose.dynamics.masks_to_flows_gpu` | دالة |
| `سيلبوس_ديناميكس_ماسكس_إلى_فلوس_جبو_3_د` | `cellpose.dynamics.masks_to_flows_gpu_3d` | دالة |
| `سيلبوس_دينويس_أضف_نويس` | `cellpose.denoise.add_noise` | دالة |
| `سيلبوس_دينويس_ديتيرمينيستيك` | `cellpose.denoise.deterministic` | دالة |
| `سيلبوس_دينويس_يمج_نورم` | `cellpose.denoise.img_norm` | دالة |
| `سيلبوس_فيت_CPSAM` | `cellpose.vit.CPSAM` | دالة |
| `سيلبوس_فيت_CPSAM_حمّل_بريترينيد` | `cellpose.vit.CPSAM.load_pretrained` | دالة |
| `سيلبوس_فيت_CPSAM_فوروارد` | `cellpose.vit.CPSAM.forward` | دالة |
| `سيلبوس_فيت_C_بنيت_بيو_يماج_IO` | `cellpose.vit.CPnetBioImageIO` | دالة |
| `سيلبوس_فيت_C_بنيت_بيو_يماج_IO_حمّل_حالة_قاموس` | `cellpose.vit.CPnetBioImageIO.load_state_dict` | دالة |
| `سيلبوس_فيت_C_بنيت_بيو_يماج_IO_حمّل_موديل` | `cellpose.vit.CPnetBioImageIO.load_model` | دالة |
| `سيلبوس_فيت_C_بنيت_بيو_يماج_IO_فوروارد` | `cellpose.vit.CPnetBioImageIO.forward` | دالة |
| `سيلبوس_فيت_أساس_موديل` | `cellpose.vit.BaseModel` | دالة |
| `سيلبوس_فيت_أساس_موديل_حمّل_موديل` | `cellpose.vit.BaseModel.load_model` | دالة |
| `سيلبوس_فيت_أساس_موديل_ساف_موديل` | `cellpose.vit.BaseModel.save_model` | دالة |
| `سيلبوس_فيت_كبدينو` | `cellpose.vit.CPDINO` | دالة |
| `سيلبوس_فيت_كبدينو_حمّل_بريترينيد` | `cellpose.vit.CPDINO.load_pretrained` | دالة |
| `سيلبوس_فيت_كبدينو_فوروارد` | `cellpose.vit.CPDINO.forward` | دالة |
| `سيلبوس_كلي_جلب_ارج_بارسير` | `cellpose.cli.get_arg_parser` | دالة |
| `سيلبوس_كور_اسيجن_ديفيك` | `cellpose.core.assign_device` | دالة |
| `سيلبوس_كور_شغّل_3D` | `cellpose.core.run_3D` | دالة |
| `سيلبوس_كور_شغّل_نيت` | `cellpose.core.run_net` | دالة |
| `سيلبوس_كور_وس_جبو` | `cellpose.core.use_gpu` | دالة |
| `سيلبوس_موديلس_جلب_باكبون` | `cellpose.models.get_backbone` | دالة |
| `سيلبوس_موديلس_جلب_وسير_موديلس` | `cellpose.models.get_user_models` | دالة |
| `سيلبوس_موديلس_ذاكرة_مؤقتة_موديل_مسار` | `cellpose.models.cache_model_path` | دالة |
| `سيلبوس_موديلس_سيلبوس_موديل` | `cellpose.models.CellposeModel` | دالة |
| `سيلبوس_موديلس_سيلبوس_موديل_يفال` | `cellpose.models.CellposeModel.eval` | دالة |
| `سيلبوس_ميتريكس_اجريجاتيد_جاكارد_فهرس` | `cellpose.metrics.aggregated_jaccard_index` | دالة |
| `سيلبوس_ميتريكس_باونداري_سكوريس` | `cellpose.metrics.boundary_scores` | دالة |
| `سيلبوس_ميتريكس_ماسك_ياوس` | `cellpose.metrics.mask_ious` | دالة |
| `سيلبوس_ميتريكس_متوسط_بريسيسيون` | `cellpose.metrics.average_precision` | دالة |
| `سيلبوس_وتيلس_احذف_يدج_ماسكس` | `cellpose.utils.remove_edge_masks` | دالة |
| `سيلبوس_وتيلس_اوتلينيس_قائمة` | `cellpose.utils.outlines_list` | دالة |
| `سيلبوس_وتيلس_اوتلينيس_قائمة_سينجل` | `cellpose.utils.outlines_list_single` | دالة |
| `سيلبوس_وتيلس_اوتلينيس_قائمة_مولتي` | `cellpose.utils.outlines_list_multi` | دالة |
| `سيلبوس_وتيلس_تقدم_إلى_لوجير` | `cellpose.utils.TqdmToLogger` | دالة |
| `سيلبوس_وتيلس_تقدم_إلى_لوجير_اكتب` | `cellpose.utils.TqdmToLogger.write` | دالة |
| `سيلبوس_وتيلس_تقدم_إلى_لوجير_فلوش` | `cellpose.utils.TqdmToLogger.flush` | دالة |
| `سيلبوس_وتيلس_جلب_اوتلين_مولتي` | `cellpose.utils.get_outline_multi` | دالة |
| `سيلبوس_وتيلس_جلب_بيريميتير` | `cellpose.utils.get_perimeter` | دالة |
| `سيلبوس_وتيلس_جلب_ماسك_إحصاءات` | `cellpose.utils.get_mask_stats` | دالة |
| `سيلبوس_وتيلس_جلب_ماسك_بيريميتيرس` | `cellpose.utils.get_mask_perimeters` | دالة |
| `سيلبوس_وتيلس_جلب_ماسك_كومباكتنيس` | `cellpose.utils.get_mask_compactness` | دالة |
| `سيلبوس_وتيلس_جلب_ماسكس_ونيت` | `cellpose.utils.get_masks_unet` | دالة |
| `سيلبوس_وتيلس_حجم_ديستريبوتيون` | `cellpose.utils.size_distribution` | دالة |
| `سيلبوس_وتيلس_دونلود_ورل_إلى_ملف` | `cellpose.utils.download_url_to_file` | دالة |
| `سيلبوس_وتيلس_دياميتيرس` | `cellpose.utils.diameters` | دالة |
| `سيلبوس_وتيلس_ديستانك_إلى_باونداري` | `cellpose.utils.distance_to_boundary` | دالة |
| `سيلبوس_وتيلس_ديلات_ماسكس` | `cellpose.utils.dilate_masks` | دالة |
| `سيلبوس_وتيلس_راديوس_ديستريبوتيون` | `cellpose.utils.radius_distribution` | دالة |
| `سيلبوس_وتيلس_رجب_إلى_هسف` | `cellpose.utils.rgb_to_hsv` | دالة |
| `سيلبوس_وتيلس_ستيتش_3_D` | `cellpose.utils.stitch3D` | دالة |
| `سيلبوس_وتيلس_سيركل_ماسك` | `cellpose.utils.circleMask` | دالة |
| `سيلبوس_وتيلس_فيل_هوليس_اند_احذف_سمال_ماسكس` | `cellpose.utils.fill_holes_and_remove_small_masks` | دالة |
| `سيلبوس_وتيلس_ماسكس_إلى_اوتلينيس` | `cellpose.utils.masks_to_outlines` | دالة |
| `سيلبوس_وتيلس_ماسكس_إلى_يدجيس` | `cellpose.utils.masks_to_edges` | دالة |
| `سيلبوس_وتيلس_هسف_إلى_رجب` | `cellpose.utils.hsv_to_rgb` | دالة |
| `سيلبوس_يو_أضف_موديل` | `cellpose.io.add_model` | دالة |
| `سيلبوس_يو_احذف_موديل` | `cellpose.io.remove_model` | دالة |
| `سيلبوس_يو_اوتلينيس_إلى_نص` | `cellpose.io.outlines_to_text` | دالة |
| `سيلبوس_يو_تشيك_دير` | `cellpose.io.check_dir` | دالة |
| `سيلبوس_يو_جلب_لابيل_فيليس` | `cellpose.io.get_label_files` | دالة |
| `سيلبوس_يو_جلب_يماج_فيليس` | `cellpose.io.get_image_files` | دالة |
| `سيلبوس_يو_حمّل_ترين_تيست_بيانات` | `cellpose.io.load_train_test_data` | دالة |
| `سيلبوس_يو_حمّل_داكس` | `cellpose.io.load_dax` | دالة |
| `سيلبوس_يو_حمّل_يماجيس_لابيلس` | `cellpose.io.load_images_labels` | دالة |
| `سيلبوس_يو_ساف_إلى_بنج` | `cellpose.io.save_to_png` | دالة |
| `سيلبوس_يو_ساف_رويس` | `cellpose.io.save_rois` | دالة |
| `سيلبوس_يو_ساف_ماسكس` | `cellpose.io.save_masks` | دالة |
| `سيلبوس_يو_لوجير_سيتوب` | `cellpose.io.logger_setup` | دالة |
| `سيلبوس_يو_ماسكس_فلوس_إلى_سيج` | `cellpose.io.masks_flows_to_seg` | دالة |
| `سيلبوس_يو_يمريد` | `cellpose.io.imread` | دالة |
| `سيلبوس_يو_يمريد_2D` | `cellpose.io.imread_2D` | دالة |
| `سيلبوس_يو_يمريد_3D` | `cellpose.io.imread_3D` | دالة |
| `سيلبوس_يو_يمساف` | `cellpose.io.imsave` | دالة |
| `سيلبوس_بلوت_سكيماج_ينابليد` | `cellpose.plot.SKIMAGE_ENABLED` | ثابت |
| `سيلبوس_بلوت_ماتبلوتليب_ينابليد` | `cellpose.plot.MATPLOTLIB_ENABLED` | ثابت |
| `سيلبوس_كور_TORCH_ينابليد` | `cellpose.core.TORCH_ENABLED` | ثابت |
| `سيلبوس_موديلس_MODEL_LIST_PATH` | `cellpose.models.MODEL_LIST_PATH` | ثابت |
| `سيلبوس_وتيلس_سكيماج_ينابليد` | `cellpose.utils.SKIMAGE_ENABLED` | ثابت |
| `سيلبوس_يو_GUI` | `cellpose.io.GUI` | ثابت |
| `سيلبوس_يو_ND2` | `cellpose.io.ND2` | ثابت |
| `سيلبوس_يو_NRRD` | `cellpose.io.NRRD` | ثابت |
| `سيلبوس_يو_سيرفير_وبلود` | `cellpose.io.SERVER_UPLOAD` | ثابت |
| `سيلبوس_يو_ماتبلوتليب` | `cellpose.io.MATPLOTLIB` | ثابت |
