Last updated: 2026-12-21

# مكتبة freezerclient للغة APL

مكتبة freezerclient للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `freezerclient`.

## التثبيت

```
عمار مكتبة تحميل freezerclient
```

أو من داخل مشروعك:

```apl
استورد freezerclient
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `freezerclient`، فلازم تكون متسطبة:

```
pip install python-freezerclient
```

## الكلمات اللي بتضيفها

**178 عنصراً عربياً** (الدوال: 174، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فريزر_كلاينت_أساس_جلب_كلينت` | `freezerclient.base.get_client` | دالة |
| `فريزر_كلاينت_أساس_فريزير_شو_واحد` | `freezerclient.base.FreezerShowOne` | دالة |
| `فريزر_كلاينت_أساس_فريزير_كوماند` | `freezerclient.base.FreezerCommand` | دالة |
| `فريزر_كلاينت_أساس_فريزير_ليستير` | `freezerclient.base.FreezerLister` | دالة |
| `فريزر_كلاينت_شيل_فريزير_شيل` | `freezerclient.shell.FreezerShell` | دالة |
| `فريزر_كلاينت_شيل_فريزير_شيل_بويلد_خيار_بارسير` | `freezerclient.shell.FreezerShell.build_option_parser` | دالة |
| `فريزر_كلاينت_شيل_فريزير_كوماند_ماناجير` | `freezerclient.shell.FreezerCommandManager` | دالة |
| `فريزر_كلاينت_شيل_فريزير_كوماند_ماناجير_حمّل_كوماندس` | `freezerclient.shell.FreezerCommandManager.load_commands` | دالة |
| `فريزر_كلاينت_شيل_مين` | `freezerclient.shell.main` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_إنشاء` | `freezerclient.v2.actions.ActionCreate` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_إنشاء_جلب_بارسير` | `freezerclient.v2.actions.ActionCreate.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_إنشاء_خذ_اكتيون` | `freezerclient.v2.actions.ActionCreate.take_action` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_احذف` | `freezerclient.v2.actions.ActionDelete` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_احذف_جلب_بارسير` | `freezerclient.v2.actions.ActionDelete.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_احذف_خذ_اكتيون` | `freezerclient.v2.actions.ActionDelete.take_action` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_حدّث` | `freezerclient.v2.actions.ActionUpdate` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_حدّث_جلب_بارسير` | `freezerclient.v2.actions.ActionUpdate.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_حدّث_خذ_اكتيون` | `freezerclient.v2.actions.ActionUpdate.take_action` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_شو` | `freezerclient.v2.actions.ActionShow` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_شو_جلب_بارسير` | `freezerclient.v2.actions.ActionShow.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_شو_خذ_اكتيون` | `freezerclient.v2.actions.ActionShow.take_action` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_قائمة` | `freezerclient.v2.actions.ActionList` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_قائمة_جلب_بارسير` | `freezerclient.v2.actions.ActionList.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_اكتيون_قائمة_خذ_اكتيون` | `freezerclient.v2.actions.ActionList.take_action` | دالة |
| `فريزر_كلاينت_ف_2_اكتيونس_فورمات_اكتيون` | `freezerclient.v2.actions.format_action` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_إنشاء` | `freezerclient.v2.backups.BackupCreate` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_إنشاء_جلب_بارسير` | `freezerclient.v2.backups.BackupCreate.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_إنشاء_خذ_اكتيون` | `freezerclient.v2.backups.BackupCreate.take_action` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_احذف` | `freezerclient.v2.backups.BackupDelete` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_احذف_جلب_بارسير` | `freezerclient.v2.backups.BackupDelete.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_احذف_خذ_اكتيون` | `freezerclient.v2.backups.BackupDelete.take_action` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_شو` | `freezerclient.v2.backups.BackupShow` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_شو_جلب_بارسير` | `freezerclient.v2.backups.BackupShow.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_شو_خذ_اكتيون` | `freezerclient.v2.backups.BackupShow.take_action` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_قائمة` | `freezerclient.v2.backups.BackupList` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_قائمة_جلب_بارسير` | `freezerclient.v2.backups.BackupList.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_باكوب_قائمة_خذ_اكتيون` | `freezerclient.v2.backups.BackupList.take_action` | دالة |
| `فريزر_كلاينت_ف_2_باكوبس_فورمات_باكوب` | `freezerclient.v2.backups.format_backup` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_إنشاء` | `freezerclient.v2.jobs.JobCreate` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_إنشاء_جلب_بارسير` | `freezerclient.v2.jobs.JobCreate.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_إنشاء_خذ_اكتيون` | `freezerclient.v2.jobs.JobCreate.take_action` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_إيقاف` | `freezerclient.v2.jobs.JobStop` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_إيقاف_جلب_بارسير` | `freezerclient.v2.jobs.JobStop.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_إيقاف_خذ_اكتيون` | `freezerclient.v2.jobs.JobStop.take_action` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_ابورت` | `freezerclient.v2.jobs.JobAbort` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_ابورت_جلب_بارسير` | `freezerclient.v2.jobs.JobAbort.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_ابورت_خذ_اكتيون` | `freezerclient.v2.jobs.JobAbort.take_action` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_احذف` | `freezerclient.v2.jobs.JobDelete` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_احذف_جلب_بارسير` | `freezerclient.v2.jobs.JobDelete.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_احذف_خذ_اكتيون` | `freezerclient.v2.jobs.JobDelete.take_action` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_بدء` | `freezerclient.v2.jobs.JobStart` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_بدء_جلب_بارسير` | `freezerclient.v2.jobs.JobStart.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_بدء_خذ_اكتيون` | `freezerclient.v2.jobs.JobStart.take_action` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_جلب` | `freezerclient.v2.jobs.JobGet` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_جلب_جلب_بارسير` | `freezerclient.v2.jobs.JobGet.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_جلب_خذ_اكتيون` | `freezerclient.v2.jobs.JobGet.take_action` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_حدّث` | `freezerclient.v2.jobs.JobUpdate` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_حدّث_جلب_بارسير` | `freezerclient.v2.jobs.JobUpdate.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_حدّث_خذ_اكتيون` | `freezerclient.v2.jobs.JobUpdate.take_action` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_شو` | `freezerclient.v2.jobs.JobShow` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_شو_جلب_بارسير` | `freezerclient.v2.jobs.JobShow.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_شو_خذ_اكتيون` | `freezerclient.v2.jobs.JobShow.take_action` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_قائمة` | `freezerclient.v2.jobs.JobList` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_قائمة_جلب_بارسير` | `freezerclient.v2.jobs.JobList.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_جوب_قائمة_خذ_اكتيون` | `freezerclient.v2.jobs.JobList.take_action` | دالة |
| `فريزر_كلاينت_ف_2_جوبس_فورمات_جوب` | `freezerclient.v2.jobs.format_job` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_أضف_جوب` | `freezerclient.v2.sessions.SessionAddJob` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_أضف_جوب_جلب_بارسير` | `freezerclient.v2.sessions.SessionAddJob.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_أضف_جوب_خذ_اكتيون` | `freezerclient.v2.sessions.SessionAddJob.take_action` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_إنشاء` | `freezerclient.v2.sessions.SessionCreate` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_إنشاء_جلب_بارسير` | `freezerclient.v2.sessions.SessionCreate.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_إنشاء_خذ_اكتيون` | `freezerclient.v2.sessions.SessionCreate.take_action` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف` | `freezerclient.v2.sessions.SessionDelete` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف_جلب_بارسير` | `freezerclient.v2.sessions.SessionDelete.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف_جوب` | `freezerclient.v2.sessions.SessionRemoveJob` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف_جوب_جلب_بارسير` | `freezerclient.v2.sessions.SessionRemoveJob.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف_جوب_خذ_اكتيون` | `freezerclient.v2.sessions.SessionRemoveJob.take_action` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف_خذ_اكتيون` | `freezerclient.v2.sessions.SessionDelete.take_action` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_بدء` | `freezerclient.v2.sessions.SessionStart` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_بدء_جلب_بارسير` | `freezerclient.v2.sessions.SessionStart.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_بدء_خذ_اكتيون` | `freezerclient.v2.sessions.SessionStart.take_action` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_حدّث` | `freezerclient.v2.sessions.SessionUpdate` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_حدّث_جلب_بارسير` | `freezerclient.v2.sessions.SessionUpdate.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_حدّث_خذ_اكتيون` | `freezerclient.v2.sessions.SessionUpdate.take_action` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_شو` | `freezerclient.v2.sessions.SessionShow` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_شو_جلب_بارسير` | `freezerclient.v2.sessions.SessionShow.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_شو_خذ_اكتيون` | `freezerclient.v2.sessions.SessionShow.take_action` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_قائمة` | `freezerclient.v2.sessions.SessionList` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_قائمة_جلب_بارسير` | `freezerclient.v2.sessions.SessionList.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_سيسيون_قائمة_خذ_اكتيون` | `freezerclient.v2.sessions.SessionList.take_action` | دالة |
| `فريزر_كلاينت_ف_2_سيسيونس_فورمات_سيسيون` | `freezerclient.v2.sessions.format_session` | دالة |
| `فريزر_كلاينت_ف_2_كلينت_كلينت` | `freezerclient.v2.client.Client` | دالة |
| `فريزر_كلاينت_ف_2_كلينت_كلينت_سيسيون` | `freezerclient.v2.client.Client.session` | دالة |
| `فريزر_كلاينت_ف_2_كلينت_كلينت_فاليدات` | `freezerclient.v2.client.Client.validate` | دالة |
| `فريزر_كلاينت_ف_2_كلينت_كلينت_كلينت_يد` | `freezerclient.v2.client.Client.client_id` | دالة |
| `فريزر_كلاينت_ف_2_كلينت_كلينت_يندبوينت` | `freezerclient.v2.client.Client.endpoint` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_فورمات_كلينت` | `freezerclient.v2.clients.format_client` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_احذف` | `freezerclient.v2.clients.ClientDelete` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_احذف_جلب_بارسير` | `freezerclient.v2.clients.ClientDelete.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_احذف_خذ_اكتيون` | `freezerclient.v2.clients.ClientDelete.take_action` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_ريجيستير` | `freezerclient.v2.clients.ClientRegister` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_ريجيستير_جلب_بارسير` | `freezerclient.v2.clients.ClientRegister.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_ريجيستير_خذ_اكتيون` | `freezerclient.v2.clients.ClientRegister.take_action` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_شو` | `freezerclient.v2.clients.ClientShow` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_شو_جلب_بارسير` | `freezerclient.v2.clients.ClientShow.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_شو_خذ_اكتيون` | `freezerclient.v2.clients.ClientShow.take_action` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_قائمة` | `freezerclient.v2.clients.ClientList` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_قائمة_جلب_بارسير` | `freezerclient.v2.clients.ClientList.get_parser` | دالة |
| `فريزر_كلاينت_ف_2_كلينتس_كلينت_قائمة_خذ_اكتيون` | `freezerclient.v2.clients.ClientList.take_action` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير` | `freezerclient.v2.managers.base.BaseManager` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير_إنشاء` | `freezerclient.v2.managers.base.BaseManager.create` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير_احذف` | `freezerclient.v2.managers.base.BaseManager.delete` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير_جلب` | `freezerclient.v2.managers.base.BaseManager.get` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير_حدّث` | `freezerclient.v2.managers.base.BaseManager.update` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير_قائمة` | `freezerclient.v2.managers.base.BaseManager.list` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير` | `freezerclient.v2.managers.actions.ActionManager` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير_إنشاء` | `freezerclient.v2.managers.actions.ActionManager.create` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير_احذف` | `freezerclient.v2.managers.actions.ActionManager.delete` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير_جلب` | `freezerclient.v2.managers.actions.ActionManager.get` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير_حدّث` | `freezerclient.v2.managers.actions.ActionManager.update` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير_قائمة` | `freezerclient.v2.managers.actions.ActionManager.list` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير` | `freezerclient.v2.managers.backups.BackupsManager` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير_إنشاء` | `freezerclient.v2.managers.backups.BackupsManager.create` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير_احذف` | `freezerclient.v2.managers.backups.BackupsManager.delete` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير_جلب` | `freezerclient.v2.managers.backups.BackupsManager.get` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير_حدّث` | `freezerclient.v2.managers.backups.BackupsManager.update` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير_قائمة` | `freezerclient.v2.managers.backups.BackupsManager.list` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير` | `freezerclient.v2.managers.jobs.JobManager` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_إنشاء` | `freezerclient.v2.managers.jobs.JobManager.create` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_إيقاف_جوب` | `freezerclient.v2.managers.jobs.JobManager.stop_job` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_ابورت_جوب` | `freezerclient.v2.managers.jobs.JobManager.abort_job` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_احذف` | `freezerclient.v2.managers.jobs.JobManager.delete` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_بدء_جوب` | `freezerclient.v2.managers.jobs.JobManager.start_job` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_جلب` | `freezerclient.v2.managers.jobs.JobManager.get` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_حدّث` | `freezerclient.v2.managers.jobs.JobManager.update` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_قائمة` | `freezerclient.v2.managers.jobs.JobManager.list` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_قائمة_كل` | `freezerclient.v2.managers.jobs.JobManager.list_all` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير` | `freezerclient.v2.managers.sessions.SessionManager` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_أضف_جوب` | `freezerclient.v2.managers.sessions.SessionManager.add_job` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_إنشاء` | `freezerclient.v2.managers.sessions.SessionManager.create` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_احذف` | `freezerclient.v2.managers.sessions.SessionManager.delete` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_احذف_جوب` | `freezerclient.v2.managers.sessions.SessionManager.remove_job` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_بدء_سيسيون` | `freezerclient.v2.managers.sessions.SessionManager.start_session` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_جلب` | `freezerclient.v2.managers.sessions.SessionManager.get` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_حدّث` | `freezerclient.v2.managers.sessions.SessionManager.update` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_قائمة` | `freezerclient.v2.managers.sessions.SessionManager.list` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_قائمة_كل` | `freezerclient.v2.managers.sessions.SessionManager.list_all` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_نهاية_سيسيون` | `freezerclient.v2.managers.sessions.SessionManager.end_session` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_كلينتس_كلينت_ماناجير` | `freezerclient.v2.managers.clients.ClientManager` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_كلينتس_كلينت_ماناجير_إنشاء` | `freezerclient.v2.managers.clients.ClientManager.create` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_كلينتس_كلينت_ماناجير_احذف` | `freezerclient.v2.managers.clients.ClientManager.delete` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_كلينتس_كلينت_ماناجير_جلب` | `freezerclient.v2.managers.clients.ClientManager.get` | دالة |
| `فريزر_كلاينت_ف_2_ماناجيرس_كلينتس_كلينت_ماناجير_قائمة` | `freezerclient.v2.managers.clients.ClientManager.list` | دالة |
| `فريزر_كلاينت_كلينت_كلينت` | `freezerclient.client.Client` | دالة |
| `فريزر_كلاينت_وتيلس_إنشاء_هيديرس_فور_ريكويست` | `freezerclient.utils.create_headers_for_request` | دالة |
| `فريزر_كلاينت_وتيلس_بريبار_سيرتش` | `freezerclient.utils.prepare_search` | دالة |
| `فريزر_كلاينت_وتيلس_تشيك_ابي_فيرسيون` | `freezerclient.utils.check_api_version` | دالة |
| `فريزر_كلاينت_وتيلس_جلب_كلينت_كلاس` | `freezerclient.utils.get_client_class` | دالة |
| `فريزر_كلاينت_وتيلس_جلب_كلينت_ينستانك` | `freezerclient.utils.get_client_instance` | دالة |
| `فريزر_كلاينت_وتيلس_دوك_فروم_جسون_ملف` | `freezerclient.utils.doc_from_json_file` | دالة |
| `فريزر_كلاينت_وتيلس_مخزّن_بروبيرتي` | `freezerclient.utils.CachedProperty` | دالة |
| `فريزر_كلاينت_وتيلس_ناميسباك` | `freezerclient.utils.Namespace` | دالة |
| `فريزر_كلاينت_وتيلس_ناميسباك_جيتاتر` | `freezerclient.utils.Namespace.getattr` | دالة |
| `فريزر_كلاينت_وتيلس_ناميسباك_ديلاتر` | `freezerclient.utils.Namespace.delattr` | دالة |
| `فريزر_كلاينت_وتيلس_ناميسباك_سيتاتر` | `freezerclient.utils.Namespace.setattr` | دالة |
| `فريزر_كلاينت_وتيلس_ناميسباك_فروم_تسلسل` | `freezerclient.utils.Namespace.from_sequence` | دالة |
| `فريزر_كلاينت_وتيلس_ناميسباك_فروم_مابينج` | `freezerclient.utils.Namespace.from_mapping` | دالة |
| `فريزر_كلاينت_وتيلس_ناميسباك_فروم_وبجيكت` | `freezerclient.utils.Namespace.from_object` | دالة |
| `فريزر_كلاينت_وتيلس_ناميسباك_هاساتر` | `freezerclient.utils.Namespace.hasattr` | دالة |
| `فريزر_كلاينت_وسك_بلوجين_بويلد_خيار_بارسير` | `freezerclient.osc.plugin.build_option_parser` | دالة |
| `فريزر_كلاينت_وسك_بلوجين_ماك_كلينت` | `freezerclient.osc.plugin.make_client` | دالة |
| `فريزر_كلاينت_يكسيبتيونس_ابي_كلينت_استثناء` | `freezerclient.exceptions.ApiClientException` | دالة |
| `فريزر_كلاينت_يكسيبتيونس_ابي_كلينت_استثناء_جلب_ميساج_فروم_ابي_ريسبونس` | `freezerclient.exceptions.ApiClientException.get_message_from_api_response` | دالة |
| `فريزر_كلاينت_يكسيبتيونس_ابي_كلينت_استثناء_جلب_ميساج_فروم_ريسبونس` | `freezerclient.exceptions.ApiClientException.get_message_from_response` | دالة |
| `فريزر_كلاينت_ف_2_كلينت_فريزير_سيرفيك_TYPE` | `freezerclient.v2.client.FREEZER_SERVICE_TYPE` | ثابت |
| `فريزر_كلاينت_وسك_بلوجين_API_NAME` | `freezerclient.osc.plugin.API_NAME` | ثابت |
| `فريزر_كلاينت_وسك_بلوجين_API_فيرسيون_خيار` | `freezerclient.osc.plugin.API_VERSION_OPTION` | ثابت |
| `فريزر_كلاينت_وسك_بلوجين_افتراضي_API_فيرسيون` | `freezerclient.osc.plugin.DEFAULT_API_VERSION` | ثابت |
