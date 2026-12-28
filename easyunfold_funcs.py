"""مولّد تلقائياً — مكتبة easyunfold لـ APL.

مكتبة easyunfold للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية easyunfold، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EASYUNFOLD_FUNCS = {
    "مكتبة_بروكار_بروكار": "easyunfold.procar.Procar",
    "مكتبة_بروكار_بروكار_اس_قاموس": "easyunfold.procar.Procar.as_dict",
    "مكتبة_بروكار_بروكار_اقرأ": "easyunfold.procar.Procar.read",
    "مكتبة_بروكار_بروكار_جلب_بروجيكتيون": "easyunfold.procar.Procar.get_projection",
    "مكتبة_بروكار_بروكار_فروم_قاموس": "easyunfold.procar.Procar.from_dict",
    "مكتبة_بروكار_بروكار_نورماليس_بروجس": "easyunfold.procar.Procar.normalise_projs",
    "مكتبة_بلوتينج_ادجوست_ليغتنيس": "easyunfold.plotting.adjust_lightness",
    "مكتبة_بلوتينج_ونفولد_بلوتير": "easyunfold.plotting.UnfoldPlotter",
    "مكتبة_بلوتينج_ونفولد_بلوتير_بلوت_بروجيكتيد": "easyunfold.plotting.UnfoldPlotter.plot_projected",
    "مكتبة_بلوتينج_ونفولد_بلوتير_بلوت_دوس": "easyunfold.plotting.UnfoldPlotter.plot_dos",
    "مكتبة_بلوتينج_ونفولد_بلوتير_بلوت_سبيكترال_فونكتيون": "easyunfold.plotting.UnfoldPlotter.plot_spectral_function",
    "مكتبة_بلوتينج_ونفولد_بلوتير_بلوت_سبيكترال_ويغتس": "easyunfold.plotting.UnfoldPlotter.plot_spectral_weights",
    "مكتبة_بلوتينج_ونفولد_بلوتير_بلوت_يفيكتيف_ماس": "easyunfold.plotting.UnfoldPlotter.plot_effective_mass",
    "مكتبة_بلوتينج_ونفولد_بلوتير_بلوت_يفيكتيف_ماس_فيت": "easyunfold.plotting.UnfoldPlotter.plot_effective_mass_fit",
    "مكتبة_بلوتينج_ينتيربولات_كولورس": "easyunfold.plotting.interpolate_colors",
    "مكتبة_كلي_أضف_بلوت_خيارات": "easyunfold.cli.add_plot_options",
    "مكتبة_كلي_أضف_مبل_ستيل_خيار": "easyunfold.cli.add_mpl_style_option",
    "مكتبة_كلي_بروسيس_دوس": "easyunfold.cli.process_dos",
    "مكتبة_كلي_برينت_سيميتري_بيانات": "easyunfold.cli.print_symmetry_data",
    "مكتبة_كلي_ماتريكس_فروم_نص": "easyunfold.cli.matrix_from_string",
    "مكتبة_وافيفون_فاسب_واف_فونكتيون": "easyunfold.wavefun.VaspWaveFunction",
    "مكتبة_وافيفون_فاسب_واف_فونكتيون_جلب_باند_كويفس": "easyunfold.wavefun.VaspWaveFunction.get_band_coeffs",
    "مكتبة_وافيفون_فاسب_واف_فونكتيون_جلب_جفيكتورس": "easyunfold.wavefun.VaspWaveFunction.get_gvectors",
    "مكتبة_وافيفون_كاستيب_واف_فونكتيون": "easyunfold.wavefun.CastepWaveFunction",
    "مكتبة_وافيفون_كاستيب_واف_فونكتيون_جلب_باند_كويفس": "easyunfold.wavefun.CastepWaveFunction.get_band_coeffs",
    "مكتبة_وافيفون_كاستيب_واف_فونكتيون_جلب_جفيكتورس": "easyunfold.wavefun.CastepWaveFunction.get_gvectors",
    "مكتبة_وافيفون_كاستيب_واف_فونكتيون_فروم_ملف": "easyunfold.wavefun.CastepWaveFunction.from_file",
    "مكتبة_وافيفون_واف_فونكتيون": "easyunfold.wavefun.WaveFunction",
    "مكتبة_وافيفون_واف_فونكتيون_جلب_باند_كويفس": "easyunfold.wavefun.WaveFunction.get_band_coeffs",
    "مكتبة_وافيفون_واف_فونكتيون_جلب_جفيكتورس": "easyunfold.wavefun.WaveFunction.get_gvectors",
    "مكتبة_وافيكار_وافيكار": "easyunfold.wavecar.Wavecar",
    "مكتبة_وافيكار_وافيكار_أغلق": "easyunfold.wavecar.Wavecar.close",
    "مكتبة_وافيكار_وافيكار_اقرأ_باند_كويفس": "easyunfold.wavecar.Wavecar.read_band_coeffs",
    "مكتبة_وافيكار_وافيكار_اقرأ_باندس": "easyunfold.wavecar.Wavecar.read_bands",
    "مكتبة_وافيكار_وافيكار_اقرأ_وف_هيدير": "easyunfold.wavecar.Wavecar.read_wf_header",
    "مكتبة_وافيكار_وافيكار_تشيك_فهرس": "easyunfold.wavecar.Wavecar.check_index",
    "مكتبة_وافيكار_وافيكار_جلب_جفيكتورس": "easyunfold.wavecar.Wavecar.get_gvectors",
    "مكتبة_وافيكار_وافيكار_ضبط_وف_بريك": "easyunfold.wavecar.Wavecar.set_wf_prec",
    "مكتبة_وافيكار_وافيكار_لوكات_ريك": "easyunfold.wavecar.Wavecar.locate_rec",
    "مكتبة_وافيكار_وافيكار_هل_جاما": "easyunfold.wavecar.Wavecar.is_gamma",
    "مكتبة_وافيكار_وافيكار_هل_سوك": "easyunfold.wavecar.Wavecar.is_soc",
    "مكتبة_وتيلس_اقرأ_كبوينتس": "easyunfold.utils.read_kpoints",
    "مكتبة_وتيلس_اقرأ_كبوينتس_سطر_فاسب": "easyunfold.utils.read_kpoints_line_vasp",
    "مكتبة_وتيلس_اقرأ_كبوينتس_فاسب": "easyunfold.utils.read_kpoints_vasp",
    "مكتبة_وتيلس_اقرأ_كبوينتس_كاستيب": "easyunfold.utils.read_kpoints_castep",
    "مكتبة_وتيلس_اكتب_كبوينتس": "easyunfold.utils.write_kpoints",
    "مكتبة_وتيلس_اكتب_كبوينتس_فاسب": "easyunfold.utils.write_kpoints_vasp",
    "مكتبة_وتيلس_اكتب_كبوينتس_كاستيب": "easyunfold.utils.write_kpoints_castep",
    "مكتبة_وتيلس_جد_فريد": "easyunfold.utils.find_unique",
    "مكتبة_وتيلس_ريدوك_كبوينتس": "easyunfold.utils.reduce_kpoints",
    "مكتبة_وتيلس_كبوينتس_يكوال": "easyunfold.utils.kpoints_equal",
    "مكتبة_وتيلس_وراب_كبوينتس": "easyunfold.utils.wrap_kpoints",
    "مكتبة_ونفولد_إنشاء_وهيت_كولورماب": "easyunfold.unfold.create_white_colormap",
    "مكتبة_ونفولد_إنشاء_وهيت_كولورماب_فروم_يكسيستينج": "easyunfold.unfold.create_white_colormap_from_existing",
    "مكتبة_ونفولد_اقرأ_بوسكار_كونتكار_يف_بريسينت": "easyunfold.unfold.read_poscar_contcar_if_present",
    "مكتبة_ونفولد_بارس_اتومس": "easyunfold.unfold.parse_atoms",
    "مكتبة_ونفولد_بارس_اتومس_يدكس": "easyunfold.unfold.parse_atoms_idx",
    "مكتبة_ونفولد_بروسيس_بروجيكتيون_خيارات": "easyunfold.unfold.process_projection_options",
    "مكتبة_ونفولد_جاوسيان_سميرينج": "easyunfold.unfold.GaussianSmearing",
    "مكتبة_ونفولد_جد_K_فروم_ك": "easyunfold.unfold.find_K_from_k",
    "مكتبة_ونفولد_جلب_سيميتري_داتاسيت": "easyunfold.unfold.get_symmetry_dataset",
    "مكتبة_ونفولد_دوّر_كبت": "easyunfold.unfold.rotate_kpt",
    "مكتبة_ونفولد_سبيكترال_فونكتيون_فروم_ويغت_سيتس": "easyunfold.unfold.spectral_function_from_weight_sets",
    "مكتبة_ونفولد_سبيكترال_ويغت_مولتيبل_ساورك": "easyunfold.unfold.spectral_weight_multiple_source",
    "مكتبة_ونفولد_كلين_لاتيكس_نص": "easyunfold.unfold.clean_latex_string",
    "مكتبة_ونفولد_كونكاتينات_سكف_كبوينتس": "easyunfold.unfold.concatenate_scf_kpoints",
    "مكتبة_ونفولد_لورينتز_سميرينج": "easyunfold.unfold.LorentzSmearing",
    "مكتبة_ونفولد_ماك_كباث": "easyunfold.unfold.make_kpath",
    "مكتبة_ونفولد_ونفولد": "easyunfold.unfold.Unfold",
    "مكتبة_ونفولد_ونفولد_K_ضبط": "easyunfold.unfold.UnfoldKSet",
    "مكتبة_ونفولد_ونفولد_K_ضبط_اس_قاموس": "easyunfold.unfold.UnfoldKSet.as_dict",
    "مكتبة_ونفولد_ونفولد_K_ضبط_اكتب_بك_كبوينتس": "easyunfold.unfold.UnfoldKSet.write_pc_kpoints",
    "مكتبة_ونفولد_ونفولد_K_ضبط_اكتب_سك_كبوينتس": "easyunfold.unfold.UnfoldKSet.write_sc_kpoints",
    "مكتبة_ونفولد_ونفولد_K_ضبط_تشيك_فيرسيون": "easyunfold.unfold.UnfoldKSet.check_version",
    "مكتبة_ونفولد_ونفولد_K_ضبط_جلب_باند_ويغت_سيتس": "easyunfold.unfold.UnfoldKSet.get_band_weight_sets",
    "مكتبة_ونفولد_ونفولد_K_ضبط_جلب_سبيكترال_فونكتيون": "easyunfold.unfold.UnfoldKSet.get_spectral_function",
    "مكتبة_ونفولد_ونفولد_K_ضبط_جلب_سبيكترال_ويغتس": "easyunfold.unfold.UnfoldKSet.get_spectral_weights",
    "مكتبة_ونفولد_ونفولد_K_ضبط_جلب_كبوينت_ديستانسيس": "easyunfold.unfold.UnfoldKSet.get_kpoint_distances",
    "مكتبة_ونفولد_ونفولد_K_ضبط_جلب_كومبينيد_كبوينت_لابيلس": "easyunfold.unfold.UnfoldKSet.get_combined_kpoint_labels",
    "مكتبة_ونفولد_ونفولد_K_ضبط_جينيرات_سك_كبوينتس": "easyunfold.unfold.UnfoldKSet.generate_sc_kpoints",
    "مكتبة_ونفولد_ونفولد_K_ضبط_حمّل_بروكارس": "easyunfold.unfold.UnfoldKSet.load_procars",
    "مكتبة_ونفولد_ونفولد_K_ضبط_فروم_اتومس": "easyunfold.unfold.UnfoldKSet.from_atoms",
    "مكتبة_ونفولد_ونفولد_K_ضبط_فروم_ملف": "easyunfold.unfold.UnfoldKSet.from_file",
    "مكتبة_ونفولد_ونفولد_K_ضبط_يكسباند_بك_كبوينتس": "easyunfold.unfold.UnfoldKSet.expand_pc_kpoints",
    "مكتبة_ونفولد_ونفولد_جد_K_فهرس": "easyunfold.unfold.Unfold.find_K_index",
    "مكتبة_ونفولد_ونفولد_جلب_فبم_كبم": "easyunfold.unfold.Unfold.get_vbm_cbm",
    "مكتبة_ونفولد_ونفولد_جلب_وفلاب_G": "easyunfold.unfold.Unfold.get_ovlap_G",
    "مكتبة_ونفولد_ونفولد_سبيكترال_فونكتيون": "easyunfold.unfold.Unfold.spectral_function",
    "مكتبة_ونفولد_ونفولد_سبيكترال_ويغت": "easyunfold.unfold.Unfold.spectral_weight",
    "مكتبة_ونفولد_ونفولد_سبيكترال_ويغت_ك": "easyunfold.unfold.Unfold.spectral_weight_k",
    "مكتبة_ونفولد_يكسباند_K_حسب_سيميتري": "easyunfold.unfold.expand_K_by_symmetry",
    "مكتبة_يفيكتيف_ماس_بوينتس_ويث_تول": "easyunfold.effective_mass.points_with_tol",
    "مكتبة_يفيكتيف_ماس_فيت_يفيكتيف_ماس": "easyunfold.effective_mass.fit_effective_mass",
    "مكتبة_يفيكتيف_ماس_فيتيد_باند": "easyunfold.effective_mass.fitted_band",
    "مكتبة_يفيكتيف_ماس_لوكات_كبوينت_سيجمينت": "easyunfold.effective_mass.locate_kpoint_segment",
    "مكتبة_يفيكتيف_ماس_يفيكتيف_ماس": "easyunfold.effective_mass.EffectiveMass",
    "مكتبة_يفيكتيف_ماس_يفيكتيف_ماس_جلب_باند_يكستريما": "easyunfold.effective_mass.EffectiveMass.get_band_extrema",
    "مكتبة_يفيكتيف_ماس_يفيكتيف_ماس_جلب_يفيكتيف_ماسيس": "easyunfold.effective_mass.EffectiveMass.get_effective_masses",
    "مكتبة_يفيكتيف_ماس_يفيكتيف_ماس_ضبط_نوك": "easyunfold.effective_mass.EffectiveMass.set_nocc",
}

EASYUNFOLD_CONSTS = {
    "مكتبة_فاسب_كونستانت_AUTOA": "easyunfold.vasp_constant.AUTOA",
    "مكتبة_فاسب_كونستانت_BOLK": "easyunfold.vasp_constant.BOLK",
    "مكتبة_فاسب_كونستانت_EDEPS": "easyunfold.vasp_constant.EDEPS",
    "مكتبة_فاسب_كونستانت_EVTOJ": "easyunfold.vasp_constant.EVTOJ",
    "مكتبة_فاسب_كونستانت_PI": "easyunfold.vasp_constant.PI",
    "مكتبة_فاسب_كونستانت_TPI": "easyunfold.vasp_constant.TPI",
    "مكتبة_فاسب_كونستانت_امتوكج": "easyunfold.vasp_constant.AMTOKG",
    "مكتبة_فاسب_كونستانت_اوتديبي": "easyunfold.vasp_constant.AUTDEBYE",
    "مكتبة_فاسب_كونستانت_اوتو2": "easyunfold.vasp_constant.AUTOA2",
    "مكتبة_فاسب_كونستانت_اوتو3": "easyunfold.vasp_constant.AUTOA3",
    "مكتبة_فاسب_كونستانت_اوتو4": "easyunfold.vasp_constant.AUTOA4",
    "مكتبة_فاسب_كونستانت_اوتو5": "easyunfold.vasp_constant.AUTOA5",
    "مكتبة_فاسب_كونستانت_بولكيف": "easyunfold.vasp_constant.BOLKEV",
    "مكتبة_فاسب_كونستانت_ريتويف": "easyunfold.vasp_constant.RYTOEV",
    "مكتبة_فاسب_كونستانت_فيليكت": "easyunfold.vasp_constant.FELECT",
    "مكتبة_فاسب_كونستانت_كليغت": "easyunfold.vasp_constant.CLIGHT",
    "مكتبة_فاسب_كونستانت_ماجمومتوينيرجي": "easyunfold.vasp_constant.MAGMOMTOENERGY",
    "مكتبة_فاسب_كونستانت_مومتوموم": "easyunfold.vasp_constant.MOMTOMOM",
    "مكتبة_فاسب_كونستانت_هسقدتم": "easyunfold.vasp_constant.HSQDTM",
    "مكتبة_فاسب_كونستانت_يفتوكال": "easyunfold.vasp_constant.EVTOKCAL",
    "مكتبة_وافيكار_AUTOA": "easyunfold.wavecar.AUTOA",
    "مكتبة_وافيكار_TPI": "easyunfold.wavecar.TPI",
    "مكتبة_وافيكار_ريتويف": "easyunfold.wavecar.RYTOEV",
    "مكتبة_وافيكار_هسقدتم": "easyunfold.wavecar.HSQDTM",
    "مكتبة_وتيلس_ATOL": "easyunfold.utils.ATOL",
}

IMPORT_MODULES = ['easyunfold', 'easyunfold.cli', 'easyunfold.effective_mass', 'easyunfold.plotting', 'easyunfold.procar', 'easyunfold.unfold', 'easyunfold.utils', 'easyunfold.vasp_constant', 'easyunfold.wavecar', 'easyunfold.wavefun']
IMPORT_CHECK = r"(?<![\w.])(?:easyunfold)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EASYUNFOLD_HELP = [
    "# easyunfold - مكتبة easyunfold للغة APL",
]

_EASYUNFOLD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _easyunfold_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EASYUNFOLD_CONSTS:
        return EASYUNFOLD_CONSTS[word]
    if word in EASYUNFOLD_FUNCS:
        return EASYUNFOLD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EASYUNFOLD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EASYUNFOLD_TOKEN.sub(_easyunfold_replace, text)
