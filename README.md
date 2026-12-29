Last updated: 2026-12-20

# مكتبة plone_session للغة APL

مكتبة plone_session للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `plone`.

## التثبيت

```
عمار مكتبة تحميل plone_session
```

أو من داخل مشروعك:

```apl
استورد plone
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `plone`، فلازم تكون متسطبة:

```
pip install plone-session
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 56، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بلون_سيشن_بروتيكت_اوثينتيكاتور_إنشاء_توكين` | `plone.protect.authenticator.createToken` | دالة |
| `بلون_سيشن_بروتيكت_اوثينتيكاتور_اوثينتيكاتور_عرض` | `plone.protect.authenticator.AuthenticatorView` | دالة |
| `بلون_سيشن_بروتيكت_اوثينتيكاتور_اوثينتيكاتور_عرض_اوثينتيكاتور` | `plone.protect.authenticator.AuthenticatorView.authenticator` | دالة |
| `بلون_سيشن_بروتيكت_اوثينتيكاتور_اوثينتيكاتور_عرض_توكين` | `plone.protect.authenticator.AuthenticatorView.token` | دالة |
| `بلون_سيشن_بروتيكت_اوثينتيكاتور_اوثينتيكاتور_عرض_فيريفي` | `plone.protect.authenticator.AuthenticatorView.verify` | دالة |
| `بلون_سيشن_بروتيكت_اوثينتيكاتور_تشيك` | `plone.protect.authenticator.check` | دالة |
| `بلون_سيشن_بروتيكت_اوثينتيكاتور_كوستوم_تشيك_اوثينتيكاتور` | `plone.protect.authenticator.CustomCheckAuthenticator` | دالة |
| `بلون_سيشن_بروتيكت_اوثينتيكاتور_هل_انونيماوس_وسير` | `plone.protect.authenticator.isAnonymousUser` | دالة |
| `بلون_سيشن_بروتيكت_بوستونلي_تشيك` | `plone.protect.postonly.check` | دالة |
| `بلون_سيشن_بروتيكت_سوبسكريبيرس_عند_وسير_لوجس_ين` | `plone.protect.subscribers.onUserLogsIn` | دالة |
| `بلون_سيشن_بروتيكت_عروض_كونفيرم_عرض` | `plone.protect.views.ConfirmView` | دالة |
| `بلون_سيشن_بروتيكت_وتيلس_أضف_توكين_إلى_ورل` | `plone.protect.utils.addTokenToUrl` | دالة |
| `بلون_سيشن_بروتيكت_وتيلس_بروتيكت` | `plone.protect.utils.protect` | دالة |
| `بلون_سيشن_بروتيكت_وتيلس_جلب_روت` | `plone.protect.utils.getRoot` | دالة |
| `بلون_سيشن_بروتيكت_وتيلس_جلب_روت_مفتاح_ماناجير` | `plone.protect.utils.getRootKeyManager` | دالة |
| `بلون_سيشن_بروتيكت_وتيلس_ساف_اكتب` | `plone.protect.utils.safeWrite` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين` | `plone.session.plugins.session.SessionPlugin` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_احذف` | `plone.session.plugins.session.SessionPlugin.remove` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_اوثينتيكات_كريدينتيالس` | `plone.session.plugins.session.SessionPlugin.authenticateCredentials` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_حدّث_كريدينتيالس` | `plone.session.plugins.session.SessionPlugin.updateCredentials` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ريسيت_كريدينتيالس` | `plone.session.plugins.session.SessionPlugin.resetCredentials` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ريفريش` | `plone.session.plugins.session.SessionPlugin.refresh` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_إنشاء_جديد_سيكريت` | `plone.session.plugins.session.SessionPlugin.manage_createNewSecret` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_إنشاء_جديد_سيكريت_روليس` | `plone.session.plugins.session.SessionPlugin.manage_createNewSecret__roles__` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_احذف_شاريد_سيكريت` | `plone.session.plugins.session.SessionPlugin.manage_removeSharedSecret` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_احذف_شاريد_سيكريت_روليس` | `plone.session.plugins.session.SessionPlugin.manage_removeSharedSecret__roles__` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_امسح_سيكريتس` | `plone.session.plugins.session.SessionPlugin.manage_clearSecrets` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_امسح_سيكريتس_روليس` | `plone.session.plugins.session.SessionPlugin.manage_clearSecrets__roles__` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_توجل_بير_وسير_كيرينج` | `plone.session.plugins.session.SessionPlugin.manage_togglePerUserKeyring` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_توجل_بير_وسير_كيرينج_روليس` | `plone.session.plugins.session.SessionPlugin.manage_togglePerUserKeyring__roles__` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_ضبط_شاريد_سيكريت` | `plone.session.plugins.session.SessionPlugin.manage_setSharedSecret` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_ماناج_ضبط_شاريد_سيكريت_روليس` | `plone.session.plugins.session.SessionPlugin.manage_setSharedSecret__roles__` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_هاف_شاريد_سيكريت` | `plone.session.plugins.session.SessionPlugin.haveSharedSecret` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_هاف_شاريد_سيكريت_روليس` | `plone.session.plugins.session.SessionPlugin.haveSharedSecret__roles__` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_سيسيون_بلوجين_يكستراكت_كريدينتيالس` | `plone.session.plugins.session.SessionPlugin.extractCredentials` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_كوكي_يكسبيراتيون_تاريخ` | `plone.session.plugins.session.cookie_expiration_date` | دالة |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_ماناج_أضف_سيسيون_بلوجين` | `plone.session.plugins.session.manage_addSessionPlugin` | دالة |
| `بلون_سيشن_سيسيون_تكتاوث_إنشاء_تيكيت` | `plone.session.tktauth.createTicket` | دالة |
| `بلون_سيشن_سيسيون_تكتاوث_ساف_نص` | `plone.session.tktauth.safe_text` | دالة |
| `بلون_سيشن_سيسيون_تكتاوث_ساف_ينكود` | `plone.session.tktauth.safe_encode` | دالة |
| `بلون_سيشن_سيسيون_تكتاوث_فاليدات_تيكيت` | `plone.session.tktauth.validateTicket` | دالة |
| `بلون_سيشن_سيسيون_تكتاوث_قسّم_تيكيت` | `plone.session.tktauth.splitTicket` | دالة |
| `بلون_سيشن_سيسيون_تكتاوث_مود_اوث_تكت_ديجيست` | `plone.session.tktauth.mod_auth_tkt_digest` | دالة |
| `بلون_سيشن_سيسيون_تكتاوث_هل_يكوال` | `plone.session.tktauth.is_equal` | دالة |
| `بلون_سيشن_سيسيون_ينيتياليز` | `plone.session.initialize` | دالة |
| `بلون_سيشن_كيرينج_دجانجو_عشوائي_جلب_عشوائي_نص` | `plone.keyring.django_random.get_random_string` | دالة |
| `بلون_سيشن_كيرينج_كيرينج_جينيرات_سيكريت` | `plone.keyring.keyring.GenerateSecret` | دالة |
| `بلون_سيشن_كيرينج_كيرينج_كيرينج` | `plone.keyring.keyring.Keyring` | دالة |
| `بلون_سيشن_كيرينج_كيرينج_كيرينج_امسح` | `plone.keyring.keyring.Keyring.clear` | دالة |
| `بلون_سيشن_كيرينج_كيرينج_كيرينج_دوّر` | `plone.keyring.keyring.Keyring.rotate` | دالة |
| `بلون_سيشن_كيرينج_كيرينج_كيرينج_عشوائي` | `plone.keyring.keyring.Keyring.random` | دالة |
| `بلون_سيشن_كيرينج_كيرينج_كيرينج_فيل` | `plone.keyring.keyring.Keyring.fill` | دالة |
| `بلون_سيشن_كيرينج_كيماناجير_مفتاح_ماناجير` | `plone.keyring.keymanager.KeyManager` | دالة |
| `بلون_سيشن_كيرينج_كيماناجير_مفتاح_ماناجير_امسح` | `plone.keyring.keymanager.KeyManager.clear` | دالة |
| `بلون_سيشن_كيرينج_كيماناجير_مفتاح_ماناجير_دوّر` | `plone.keyring.keymanager.KeyManager.rotate` | دالة |
| `بلون_سيشن_كيرينج_كيماناجير_مفتاح_ماناجير_سيكريت` | `plone.keyring.keymanager.KeyManager.secret` | دالة |
| `بلون_سيشن_بروتيكت_اوثينتيكاتور_انونيماوس_USER` | `plone.protect.authenticator.ANONYMOUS_USER` | ثابت |
| `بلون_سيشن_بروتيكت_وتيلس_SAFE_WRITE_KEY` | `plone.protect.utils.SAFE_WRITE_KEY` | ثابت |
| `بلون_سيشن_سيسيون_بلوجينس_سيسيون_EMPTY_GIF` | `plone.session.plugins.session.EMPTY_GIF` | ثابت |
| `بلون_سيشن_كيرينج_دجانجو_عشوائي_سيكريت` | `plone.keyring.django_random.SECRET` | ثابت |
