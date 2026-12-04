"""مولّد تلقائياً — مكتبة grimp لـ APL.

مكتبة grimp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية grimp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRIMP_FUNCS = {
    "جريمب_ابليكاتيون_إعداد_سيتينجس": "grimp.application.config.Settings",
    "جريمب_ابليكاتيون_إعداد_سيتينجس_انسخ": "grimp.application.config.Settings.copy",
    "جريمب_ابليكاتيون_إعداد_سيتينجس_كونفيجور": "grimp.application.config.Settings.configure",
    "جريمب_ابليكاتيون_بورتس_باكاجيفيندير_مجرد_باكاج_فيندير": "grimp.application.ports.packagefinder.AbstractPackageFinder",
    "جريمب_ابليكاتيون_بورتس_باكاجيفيندير_مجرد_باكاج_فيندير_ديتيرمين_باكاج_ديريكتوريس": "grimp.application.ports.packagefinder.AbstractPackageFinder.determine_package_directories",
    "جريمب_ابليكاتيون_بورتس_تيمينج_تيمير": "grimp.application.ports.timing.Timer",
    "جريمب_ابليكاتيون_بورتس_تيمينج_تيمير_جلب_كورينت_وقت": "grimp.application.ports.timing.Timer.get_current_time",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_باسيك_ملف_سيستيم": "grimp.application.ports.filesystem.BasicFileSystem",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_باسيك_ملف_سيستيم_اربط": "grimp.application.ports.filesystem.BasicFileSystem.join",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_باسيك_ملف_سيستيم_اقرأ": "grimp.application.ports.filesystem.BasicFileSystem.read",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_باسيك_ملف_سيستيم_اكتب": "grimp.application.ports.filesystem.BasicFileSystem.write",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_باسيك_ملف_سيستيم_قسّم": "grimp.application.ports.filesystem.BasicFileSystem.split",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_باسيك_ملف_سيستيم_يكسيستس": "grimp.application.ports.filesystem.BasicFileSystem.exists",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_مجرد_ملف_سيستيم": "grimp.application.ports.filesystem.AbstractFileSystem",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_مجرد_ملف_سيستيم_اربط": "grimp.application.ports.filesystem.AbstractFileSystem.join",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_مجرد_ملف_سيستيم_اقرأ": "grimp.application.ports.filesystem.AbstractFileSystem.read",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_مجرد_ملف_سيستيم_اكتب": "grimp.application.ports.filesystem.AbstractFileSystem.write",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_مجرد_ملف_سيستيم_جلب_متيم": "grimp.application.ports.filesystem.AbstractFileSystem.get_mtime",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_مجرد_ملف_سيستيم_ديرنام": "grimp.application.ports.filesystem.AbstractFileSystem.dirname",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_مجرد_ملف_سيستيم_قسّم": "grimp.application.ports.filesystem.AbstractFileSystem.split",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_مجرد_ملف_سيستيم_كونفيرت_إلى_باسيك": "grimp.application.ports.filesystem.AbstractFileSystem.convert_to_basic",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_مجرد_ملف_سيستيم_والك": "grimp.application.ports.filesystem.AbstractFileSystem.walk",
    "جريمب_ابليكاتيون_بورتس_فيليسيستيم_مجرد_ملف_سيستيم_يكسيستس": "grimp.application.ports.filesystem.AbstractFileSystem.exists",
    "جريمب_ابليكاتيون_بورتس_كاتشينج_ذاكرة_مؤقتة": "grimp.application.ports.caching.Cache",
    "جريمب_ابليكاتيون_بورتس_كاتشينج_ذاكرة_مؤقتة_اقرأ_يمبورتس": "grimp.application.ports.caching.Cache.read_imports",
    "جريمب_ابليكاتيون_بورتس_كاتشينج_ذاكرة_مؤقتة_اكتب": "grimp.application.ports.caching.Cache.write",
    "جريمب_ابليكاتيون_بورتس_كاتشينج_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دير_ور_افتراضي": "grimp.application.ports.caching.Cache.cache_dir_or_default",
    "جريمب_ابليكاتيون_بورتس_كاتشينج_ذاكرة_مؤقتة_سيتوب": "grimp.application.ports.caching.Cache.setup",
    "جريمب_ابليكاتيون_بورتس_كاتشينج_ذاكرة_مؤقتة_ميس": "grimp.application.ports.caching.CacheMiss",
    "جريمب_ابليكاتيون_بورتس_مودوليفيندير_فاوند_باكاج": "grimp.application.ports.modulefinder.FoundPackage",
    "جريمب_ابليكاتيون_بورتس_مودوليفيندير_مجرد_مودول_فيندير": "grimp.application.ports.modulefinder.AbstractModuleFinder",
    "جريمب_ابليكاتيون_بورتس_مودوليفيندير_مجرد_مودول_فيندير_جد_باكاج": "grimp.application.ports.modulefinder.AbstractModuleFinder.find_package",
    "جريمب_ابليكاتيون_بورتس_مودوليفيندير_مودول_ملف": "grimp.application.ports.modulefinder.ModuleFile",
    "جريمب_ابليكاتيون_جراف_ديتيليد_يمبورت": "grimp.application.graph.DetailedImport",
    "جريمب_ابليكاتيون_جراف_يمبورت": "grimp.application.graph.Import",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف": "grimp.application.graph.ImportGraph",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_أضف_مودول": "grimp.application.graph.ImportGraph.add_module",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_أضف_يمبورت": "grimp.application.graph.ImportGraph.add_import",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_احذف_مودول": "grimp.application.graph.ImportGraph.remove_module",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_احذف_يمبورت": "grimp.application.graph.ImportGraph.remove_import",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_الأقصر_تشينس": "grimp.application.graph.ImportGraph.find_shortest_chains",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_الأقصر_سلسلة": "grimp.application.graph.ImportGraph.find_shortest_chain",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_تشيلدرين": "grimp.application.graph.ImportGraph.find_children",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_دونستريم_مودوليس": "grimp.application.graph.ImportGraph.find_downstream_modules",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_ديسيندانتس": "grimp.application.graph.ImportGraph.find_descendants",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_ماتشينج_ديريكت_يمبورتس": "grimp.application.graph.ImportGraph.find_matching_direct_imports",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_ماتشينج_مودوليس": "grimp.application.graph.ImportGraph.find_matching_modules",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_مودوليس_ثات_ديريكتلي_يمبورت": "grimp.application.graph.ImportGraph.find_modules_that_directly_import",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_مودوليس_ديريكتلي_يمبورتيد_حسب": "grimp.application.graph.ImportGraph.find_modules_directly_imported_by",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_وبستريم_مودوليس": "grimp.application.graph.ImportGraph.find_upstream_modules",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جد_يليجال_ديبيندينسيس_فور_ليرس": "grimp.application.graph.ImportGraph.find_illegal_dependencies_for_layers",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_جلب_يمبورت_ديتيلس": "grimp.application.graph.ImportGraph.get_import_details",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_ديريكت_يمبورت_يكسيستس": "grimp.application.graph.ImportGraph.direct_import_exists",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_سكواش_مودول": "grimp.application.graph.ImportGraph.squash_module",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_سلسلة_يكسيستس": "grimp.application.graph.ImportGraph.chain_exists",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_عدد_يمبورتس": "grimp.application.graph.ImportGraph.count_imports",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_نومينات_دورة_بريكيرس": "grimp.application.graph.ImportGraph.nominate_cycle_breakers",
    "جريمب_ابليكاتيون_جراف_يمبورت_جراف_هل_مودول_سكواشيد": "grimp.application.graph.ImportGraph.is_module_squashed",
    "جريمب_ابليكاتيون_سكانينج_سكان_يمبورتس": "grimp.application.scanning.scan_imports",
    "جريمب_ابليكاتيون_وسيكاسيس_بويلد_جراف": "grimp.application.usecases.build_graph",
    "جريمب_ابليكاتيون_وسيكاسيس_نوت_سوبليد": "grimp.application.usecases.NotSupplied",
    "جريمب_ادابتورس_باكاجيفيندير_يمبورت_ليب_باكاج_فيندير": "grimp.adaptors.packagefinder.ImportLibPackageFinder",
    "جريمب_ادابتورس_باكاجيفيندير_يمبورت_ليب_باكاج_فيندير_ديتيرمين_باكاج_ديريكتوريس": "grimp.adaptors.packagefinder.ImportLibPackageFinder.determine_package_directories",
    "جريمب_ادابتورس_تيمينج_سيستيم_كلوك_تيمير": "grimp.adaptors.timing.SystemClockTimer",
    "جريمب_ادابتورس_تيمينج_سيستيم_كلوك_تيمير_جلب_كورينت_وقت": "grimp.adaptors.timing.SystemClockTimer.get_current_time",
    "جريمب_ادابتورس_فيليسيستيم_ملف_سيستيم": "grimp.adaptors.filesystem.FileSystem",
    "جريمب_ادابتورس_فيليسيستيم_ملف_سيستيم_اربط": "grimp.adaptors.filesystem.FileSystem.join",
    "جريمب_ادابتورس_فيليسيستيم_ملف_سيستيم_اقرأ": "grimp.adaptors.filesystem.FileSystem.read",
    "جريمب_ادابتورس_فيليسيستيم_ملف_سيستيم_اكتب": "grimp.adaptors.filesystem.FileSystem.write",
    "جريمب_ادابتورس_فيليسيستيم_ملف_سيستيم_جلب_متيم": "grimp.adaptors.filesystem.FileSystem.get_mtime",
    "جريمب_ادابتورس_فيليسيستيم_ملف_سيستيم_ديرنام": "grimp.adaptors.filesystem.FileSystem.dirname",
    "جريمب_ادابتورس_فيليسيستيم_ملف_سيستيم_قسّم": "grimp.adaptors.filesystem.FileSystem.split",
    "جريمب_ادابتورس_فيليسيستيم_ملف_سيستيم_كونفيرت_إلى_باسيك": "grimp.adaptors.filesystem.FileSystem.convert_to_basic",
    "جريمب_ادابتورس_فيليسيستيم_ملف_سيستيم_والك": "grimp.adaptors.filesystem.FileSystem.walk",
    "جريمب_ادابتورس_فيليسيستيم_ملف_سيستيم_يكسيستس": "grimp.adaptors.filesystem.FileSystem.exists",
    "جريمب_ادابتورس_كاتشينج_ذاكرة_مؤقتة": "grimp.adaptors.caching.Cache",
    "جريمب_ادابتورس_كاتشينج_ذاكرة_مؤقتة_اقرأ_يمبورتس": "grimp.adaptors.caching.Cache.read_imports",
    "جريمب_ادابتورس_كاتشينج_ذاكرة_مؤقتة_اكتب": "grimp.adaptors.caching.Cache.write",
    "جريمب_ادابتورس_كاتشينج_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دير_ور_افتراضي": "grimp.adaptors.caching.Cache.cache_dir_or_default",
    "جريمب_ادابتورس_كاتشينج_ذاكرة_مؤقتة_سيتوب": "grimp.adaptors.caching.Cache.setup",
    "جريمب_ادابتورس_كاتشينج_ذاكرة_مؤقتة_ملف_نامير": "grimp.adaptors.caching.CacheFileNamer",
    "جريمب_ادابتورس_كاتشينج_ذاكرة_مؤقتة_ملف_نامير_ماك_بيانات_ملف_اسم": "grimp.adaptors.caching.CacheFileNamer.make_data_file_name",
    "جريمب_ادابتورس_كاتشينج_ذاكرة_مؤقتة_ملف_نامير_ماك_بيانات_ملف_فريد_نص": "grimp.adaptors.caching.CacheFileNamer.make_data_file_unique_string",
    "جريمب_ادابتورس_كاتشينج_ذاكرة_مؤقتة_ملف_نامير_ماك_ميتا_ملف_اسم": "grimp.adaptors.caching.CacheFileNamer.make_meta_file_name",
    "جريمب_ادابتورس_مودوليفيندير_مودول_فيندير": "grimp.adaptors.modulefinder.ModuleFinder",
    "جريمب_ادابتورس_مودوليفيندير_مودول_فيندير_جد_باكاج": "grimp.adaptors.modulefinder.ModuleFinder.find_package",
    "جريمب_دومين_اناليسيس_باكاج_ديبيندينسي": "grimp.domain.analysis.PackageDependency",
    "جريمب_دومين_اناليسيس_باكاج_ديبيندينسي_جديد": "grimp.domain.analysis.PackageDependency.new",
    "جريمب_دومين_اناليسيس_راوت": "grimp.domain.analysis.Route",
    "جريمب_دومين_اناليسيس_راوت_جديد": "grimp.domain.analysis.Route.new",
    "جريمب_دومين_اناليسيس_راوت_سينجل_تشينيد": "grimp.domain.analysis.Route.single_chained",
    "جريمب_دومين_فالويوبجيكتس_ديريكت_يمبورت": "grimp.domain.valueobjects.DirectImport",
    "جريمب_دومين_فالويوبجيكتس_لير": "grimp.domain.valueobjects.Layer",
    "جريمب_دومين_فالويوبجيكتس_مودول": "grimp.domain.valueobjects.Module",
    "جريمب_دومين_فالويوبجيكتس_مودول_هل_تشيلد_من": "grimp.domain.valueobjects.Module.is_child_of",
    "جريمب_دومين_فالويوبجيكتس_مودول_هل_ديسيندانت_من": "grimp.domain.valueobjects.Module.is_descendant_of",
    "جريمب_يكسيبتيونس_جريمب_استثناء": "grimp.exceptions.GrimpException",
    "جريمب_يكسيبتيونس_ساورك_سينتاكس_خطأ": "grimp.exceptions.SourceSyntaxError",
    "جريمب_يكسيبتيونس_مودول_نوت_بريسينت": "grimp.exceptions.ModuleNotPresent",
    "جريمب_يكسيبتيونس_نو_سوتش_كونتينير": "grimp.exceptions.NoSuchContainer",
    "جريمب_يكسيبتيونس_نوت_A_توب_ليفيل_مودول": "grimp.exceptions.NotATopLevelModule",
    "جريمب_يكسيبتيونس_ينفاليد_مودول_يكسبريسيون": "grimp.exceptions.InvalidModuleExpression",
    "جريمب_يكسيبتيونس_ينفاليد_يمبورت_يكسبريسيون": "grimp.exceptions.InvalidImportExpression",
}

GRIMP_CONSTS = {
    "جريمب_ادابتورس_كاتشينج_ذاكرة_مؤقتة_افتراضي_CACHE_DIR": "grimp.adaptors.caching.Cache.DEFAULT_CACHE_DIR",
}

IMPORT_MODULES = ['grimp', 'grimp.adaptors.caching', 'grimp.adaptors.filesystem', 'grimp.adaptors.modulefinder', 'grimp.adaptors.packagefinder', 'grimp.adaptors.timing', 'grimp.application.config', 'grimp.application.graph', 'grimp.application.ports.caching', 'grimp.application.ports.filesystem', 'grimp.application.ports.modulefinder', 'grimp.application.ports.packagefinder', 'grimp.application.ports.timing', 'grimp.application.scanning', 'grimp.application.usecases', 'grimp.domain.analysis', 'grimp.domain.valueobjects', 'grimp.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:grimp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRIMP_HELP = [
    "# grimp - مكتبة grimp للغة APL",
]

_GRIMP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _grimp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRIMP_CONSTS:
        return GRIMP_CONSTS[word]
    if word in GRIMP_FUNCS:
        return GRIMP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRIMP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRIMP_TOKEN.sub(_grimp_replace, text)
