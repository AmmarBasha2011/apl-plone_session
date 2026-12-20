"""مولّد تلقائياً — مكتبة plone_session لـ APL.

مكتبة plone_session للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plone، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLONE_SESSION_FUNCS = {
    "بلون_سيشن_بروتيكت_اوثينتيكاتور_إنشاء_توكين": "plone.protect.authenticator.createToken",
    "بلون_سيشن_بروتيكت_اوثينتيكاتور_اوثينتيكاتور_عرض": "plone.protect.authenticator.AuthenticatorView",
    "بلون_سيشن_بروتيكت_اوثينتيكاتور_اوثينتيكاتور_عرض_اوثينتيكاتور": "plone.protect.authenticator.AuthenticatorView.authenticator",
    "بلون_سيشن_بروتيكت_اوثينتيكاتور_اوثينتيكاتور_عرض_توكين": "plone.protect.authenticator.AuthenticatorView.token",
    "بلون_سيشن_بروتيكت_اوثينتيكاتور_اوثينتيكاتور_عرض_فيريفي": "plone.protect.authenticator.AuthenticatorView.verify",
    "بلون_سيشن_بروتيكت_اوثينتيكاتور_تشيك": "plone.protect.authenticator.check",
    "بلون_سيشن_بروتيكت_اوثينتيكاتور_كوستوم_تشيك_اوثينتيكاتور": "plone.protect.authenticator.CustomCheckAuthenticator",
    "بلون_سيشن_بروتيكت_اوثينتيكاتور_هل_انونيماوس_وسير": "plone.protect.authenticator.isAnonymousUser",
    "بلون_سيشن_بروتيكت_بوستونلي_تشيك": "plone.protect.postonly.check",
    "بلون_سيشن_بروتيكت_سوبسكريبيرس_عند_وسير_لوجس_ين": "plone.protect.subscribers.onUserLogsIn",
    "بلون_سيشن_بروتيكت_عروض_كونفيرم_عرض": "plone.protect.views.ConfirmView",
    "بلون_سيشن_بروتيكت_وتيلس_أضف_توكين_إلى_ورل": "plone.protect.utils.addTokenToUrl",
    "بلون_سيشن_بروتيكت_وتيلس_بروتيكت": "plone.protect.utils.protect",
    "بلون_سيشن_بروتيكت_وتيلس_جلب_روت": "plone.protect.utils.getRoot",
    "بلون_سيشن_بروتيكت_وتيلس_جلب_روت_مفتاح_ماناجير": "plone.protect.utils.getRootKeyManager",
    "بلون_سيشن_بروتيكت_وتيلس_ساف_اكتب": "plone.protect.utils.safeWrite",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين": "plone.session.plugins.session.SessionPlugin",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_احذف": "plone.session.plugins.session.SessionPlugin.remove",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_اوثينتيكات_كريدينتيالس": "plone.session.plugins.session.SessionPlugin.authenticateCredentials",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_حدّث_كريدينتيالس": "plone.session.plugins.session.SessionPlugin.updateCredentials",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ريسيت_كريدينتيالس": "plone.session.plugins.session.SessionPlugin.resetCredentials",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ريفريش": "plone.session.plugins.session.SessionPlugin.refresh",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_إنشاء_جديد_سيكريت": "plone.session.plugins.session.SessionPlugin.manage_createNewSecret",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_إنشاء_جديد_سيكريت_روليس": "plone.session.plugins.session.SessionPlugin.manage_createNewSecret__roles__",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_احذف_شاريد_سيكريت": "plone.session.plugins.session.SessionPlugin.manage_removeSharedSecret",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_احذف_شاريد_سيكريت_روليس": "plone.session.plugins.session.SessionPlugin.manage_removeSharedSecret__roles__",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_امسح_سيكريتس": "plone.session.plugins.session.SessionPlugin.manage_clearSecrets",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_امسح_سيكريتس_روليس": "plone.session.plugins.session.SessionPlugin.manage_clearSecrets__roles__",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_توجل_بير_وسير_كيرينج": "plone.session.plugins.session.SessionPlugin.manage_togglePerUserKeyring",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_توجل_بير_وسير_كيرينج_روليس": "plone.session.plugins.session.SessionPlugin.manage_togglePerUserKeyring__roles__",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_ضبط_شاريد_سيكريت": "plone.session.plugins.session.SessionPlugin.manage_setSharedSecret",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_ضبط_شاريد_سيكريت_روليس": "plone.session.plugins.session.SessionPlugin.manage_setSharedSecret__roles__",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_هاف_شاريد_سيكريت": "plone.session.plugins.session.SessionPlugin.haveSharedSecret",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_هاف_شاريد_سيكريت_روليس": "plone.session.plugins.session.SessionPlugin.haveSharedSecret__roles__",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_يكستراكت_كريدينتيالس": "plone.session.plugins.session.SessionPlugin.extractCredentials",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_كوكي_يكسبيراتيون_تاريخ": "plone.session.plugins.session.cookie_expiration_date",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_ماناج_أضف_سيسيون_بلوجين": "plone.session.plugins.session.manage_addSessionPlugin",
    "بلون_سيشن_سيسيون_تكتاوث_إنشاء_تيكيت": "plone.session.tktauth.createTicket",
    "بلون_سيشن_سيسيون_تكتاوث_ساف_نص": "plone.session.tktauth.safe_text",
    "بلون_سيشن_سيسيون_تكتاوث_ساف_ينكود": "plone.session.tktauth.safe_encode",
    "بلون_سيشن_سيسيون_تكتاوث_فاليدات_تيكيت": "plone.session.tktauth.validateTicket",
    "بلون_سيشن_سيسيون_تكتاوث_قسّم_تيكيت": "plone.session.tktauth.splitTicket",
    "بلون_سيشن_سيسيون_تكتاوث_مود_اوث_تكت_ديجيست": "plone.session.tktauth.mod_auth_tkt_digest",
    "بلون_سيشن_سيسيون_تكتاوث_هل_يكوال": "plone.session.tktauth.is_equal",
    "بلون_سيشن_سيسيون_ينيتياليز": "plone.session.initialize",
    "بلون_سيشن_كيرينج_دجانجو_عشوائي_جلب_عشوائي_نص": "plone.keyring.django_random.get_random_string",
    "بلون_سيشن_كيرينج_كيرينج_جينيرات_سيكريت": "plone.keyring.keyring.GenerateSecret",
    "بلون_سيشن_كيرينج_كيرينج_كيرينج": "plone.keyring.keyring.Keyring",
    "بلون_سيشن_كيرينج_كيرينج_كيرينج_امسح": "plone.keyring.keyring.Keyring.clear",
    "بلون_سيشن_كيرينج_كيرينج_كيرينج_دوّر": "plone.keyring.keyring.Keyring.rotate",
    "بلون_سيشن_كيرينج_كيرينج_كيرينج_عشوائي": "plone.keyring.keyring.Keyring.random",
    "بلون_سيشن_كيرينج_كيرينج_كيرينج_فيل": "plone.keyring.keyring.Keyring.fill",
    "بلون_سيشن_كيرينج_كيماناجير_مفتاح_ماناجير": "plone.keyring.keymanager.KeyManager",
    "بلون_سيشن_كيرينج_كيماناجير_مفتاح_ماناجير_امسح": "plone.keyring.keymanager.KeyManager.clear",
    "بلون_سيشن_كيرينج_كيماناجير_مفتاح_ماناجير_دوّر": "plone.keyring.keymanager.KeyManager.rotate",
    "بلون_سيشن_كيرينج_كيماناجير_مفتاح_ماناجير_سيكريت": "plone.keyring.keymanager.KeyManager.secret",
}

PLONE_SESSION_CONSTS = {
    "بلون_سيشن_بروتيكت_اوثينتيكاتور_انونيماوس_USER": "plone.protect.authenticator.ANONYMOUS_USER",
    "بلون_سيشن_بروتيكت_وتيلس_SAFE_WRITE_KEY": "plone.protect.utils.SAFE_WRITE_KEY",
    "بلون_سيشن_سيسيون_بلوجينس_سيسيون_EMPTY_GIF": "plone.session.plugins.session.EMPTY_GIF",
    "بلون_سيشن_كيرينج_دجانجو_عشوائي_سيكريت": "plone.keyring.django_random.SECRET",
}

IMPORT_MODULES = ['plone', 'plone.keyring.django_random', 'plone.keyring.keymanager', 'plone.keyring.keyring', 'plone.protect.authenticator', 'plone.protect.postonly', 'plone.protect.subscribers', 'plone.protect.utils', 'plone.protect.views', 'plone.session', 'plone.session.plugins.session', 'plone.session.tktauth']
IMPORT_CHECK = r"(?<![\w.])(?:plone)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLONE_SESSION_HELP = [
    "# plone_session - مكتبة plone_session للغة APL",
]

_PLONE_SESSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plone_session_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLONE_SESSION_CONSTS:
        return PLONE_SESSION_CONSTS[word]
    if word in PLONE_SESSION_FUNCS:
        return PLONE_SESSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLONE_SESSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLONE_SESSION_TOKEN.sub(_plone_session_replace, text)
