"""مولّد تلقائياً — مكتبة freezerclient لـ APL.

مكتبة freezerclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية freezerclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FREEZERCLIENT_FUNCS = {
    "فريزر_كلاينت_أساس_جلب_كلينت": "freezerclient.base.get_client",
    "فريزر_كلاينت_أساس_فريزير_شو_واحد": "freezerclient.base.FreezerShowOne",
    "فريزر_كلاينت_أساس_فريزير_كوماند": "freezerclient.base.FreezerCommand",
    "فريزر_كلاينت_أساس_فريزير_ليستير": "freezerclient.base.FreezerLister",
    "فريزر_كلاينت_شيل_فريزير_شيل": "freezerclient.shell.FreezerShell",
    "فريزر_كلاينت_شيل_فريزير_شيل_بويلد_خيار_بارسير": "freezerclient.shell.FreezerShell.build_option_parser",
    "فريزر_كلاينت_شيل_فريزير_كوماند_ماناجير": "freezerclient.shell.FreezerCommandManager",
    "فريزر_كلاينت_شيل_فريزير_كوماند_ماناجير_حمّل_كوماندس": "freezerclient.shell.FreezerCommandManager.load_commands",
    "فريزر_كلاينت_شيل_مين": "freezerclient.shell.main",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_إنشاء": "freezerclient.v2.actions.ActionCreate",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_إنشاء_جلب_بارسير": "freezerclient.v2.actions.ActionCreate.get_parser",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_إنشاء_خذ_اكتيون": "freezerclient.v2.actions.ActionCreate.take_action",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_احذف": "freezerclient.v2.actions.ActionDelete",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_احذف_جلب_بارسير": "freezerclient.v2.actions.ActionDelete.get_parser",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_احذف_خذ_اكتيون": "freezerclient.v2.actions.ActionDelete.take_action",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_حدّث": "freezerclient.v2.actions.ActionUpdate",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_حدّث_جلب_بارسير": "freezerclient.v2.actions.ActionUpdate.get_parser",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_حدّث_خذ_اكتيون": "freezerclient.v2.actions.ActionUpdate.take_action",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_شو": "freezerclient.v2.actions.ActionShow",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_شو_جلب_بارسير": "freezerclient.v2.actions.ActionShow.get_parser",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_شو_خذ_اكتيون": "freezerclient.v2.actions.ActionShow.take_action",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_قائمة": "freezerclient.v2.actions.ActionList",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_قائمة_جلب_بارسير": "freezerclient.v2.actions.ActionList.get_parser",
    "فريزر_كلاينت_ف_2_اكتيونس_اكتيون_قائمة_خذ_اكتيون": "freezerclient.v2.actions.ActionList.take_action",
    "فريزر_كلاينت_ف_2_اكتيونس_فورمات_اكتيون": "freezerclient.v2.actions.format_action",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_إنشاء": "freezerclient.v2.backups.BackupCreate",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_إنشاء_جلب_بارسير": "freezerclient.v2.backups.BackupCreate.get_parser",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_إنشاء_خذ_اكتيون": "freezerclient.v2.backups.BackupCreate.take_action",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_احذف": "freezerclient.v2.backups.BackupDelete",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_احذف_جلب_بارسير": "freezerclient.v2.backups.BackupDelete.get_parser",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_احذف_خذ_اكتيون": "freezerclient.v2.backups.BackupDelete.take_action",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_شو": "freezerclient.v2.backups.BackupShow",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_شو_جلب_بارسير": "freezerclient.v2.backups.BackupShow.get_parser",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_شو_خذ_اكتيون": "freezerclient.v2.backups.BackupShow.take_action",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_قائمة": "freezerclient.v2.backups.BackupList",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_قائمة_جلب_بارسير": "freezerclient.v2.backups.BackupList.get_parser",
    "فريزر_كلاينت_ف_2_باكوبس_باكوب_قائمة_خذ_اكتيون": "freezerclient.v2.backups.BackupList.take_action",
    "فريزر_كلاينت_ف_2_باكوبس_فورمات_باكوب": "freezerclient.v2.backups.format_backup",
    "فريزر_كلاينت_ف_2_جوبس_جوب_إنشاء": "freezerclient.v2.jobs.JobCreate",
    "فريزر_كلاينت_ف_2_جوبس_جوب_إنشاء_جلب_بارسير": "freezerclient.v2.jobs.JobCreate.get_parser",
    "فريزر_كلاينت_ف_2_جوبس_جوب_إنشاء_خذ_اكتيون": "freezerclient.v2.jobs.JobCreate.take_action",
    "فريزر_كلاينت_ف_2_جوبس_جوب_إيقاف": "freezerclient.v2.jobs.JobStop",
    "فريزر_كلاينت_ف_2_جوبس_جوب_إيقاف_جلب_بارسير": "freezerclient.v2.jobs.JobStop.get_parser",
    "فريزر_كلاينت_ف_2_جوبس_جوب_إيقاف_خذ_اكتيون": "freezerclient.v2.jobs.JobStop.take_action",
    "فريزر_كلاينت_ف_2_جوبس_جوب_ابورت": "freezerclient.v2.jobs.JobAbort",
    "فريزر_كلاينت_ف_2_جوبس_جوب_ابورت_جلب_بارسير": "freezerclient.v2.jobs.JobAbort.get_parser",
    "فريزر_كلاينت_ف_2_جوبس_جوب_ابورت_خذ_اكتيون": "freezerclient.v2.jobs.JobAbort.take_action",
    "فريزر_كلاينت_ف_2_جوبس_جوب_احذف": "freezerclient.v2.jobs.JobDelete",
    "فريزر_كلاينت_ف_2_جوبس_جوب_احذف_جلب_بارسير": "freezerclient.v2.jobs.JobDelete.get_parser",
    "فريزر_كلاينت_ف_2_جوبس_جوب_احذف_خذ_اكتيون": "freezerclient.v2.jobs.JobDelete.take_action",
    "فريزر_كلاينت_ف_2_جوبس_جوب_بدء": "freezerclient.v2.jobs.JobStart",
    "فريزر_كلاينت_ف_2_جوبس_جوب_بدء_جلب_بارسير": "freezerclient.v2.jobs.JobStart.get_parser",
    "فريزر_كلاينت_ف_2_جوبس_جوب_بدء_خذ_اكتيون": "freezerclient.v2.jobs.JobStart.take_action",
    "فريزر_كلاينت_ف_2_جوبس_جوب_جلب": "freezerclient.v2.jobs.JobGet",
    "فريزر_كلاينت_ف_2_جوبس_جوب_جلب_جلب_بارسير": "freezerclient.v2.jobs.JobGet.get_parser",
    "فريزر_كلاينت_ف_2_جوبس_جوب_جلب_خذ_اكتيون": "freezerclient.v2.jobs.JobGet.take_action",
    "فريزر_كلاينت_ف_2_جوبس_جوب_حدّث": "freezerclient.v2.jobs.JobUpdate",
    "فريزر_كلاينت_ف_2_جوبس_جوب_حدّث_جلب_بارسير": "freezerclient.v2.jobs.JobUpdate.get_parser",
    "فريزر_كلاينت_ف_2_جوبس_جوب_حدّث_خذ_اكتيون": "freezerclient.v2.jobs.JobUpdate.take_action",
    "فريزر_كلاينت_ف_2_جوبس_جوب_شو": "freezerclient.v2.jobs.JobShow",
    "فريزر_كلاينت_ف_2_جوبس_جوب_شو_جلب_بارسير": "freezerclient.v2.jobs.JobShow.get_parser",
    "فريزر_كلاينت_ف_2_جوبس_جوب_شو_خذ_اكتيون": "freezerclient.v2.jobs.JobShow.take_action",
    "فريزر_كلاينت_ف_2_جوبس_جوب_قائمة": "freezerclient.v2.jobs.JobList",
    "فريزر_كلاينت_ف_2_جوبس_جوب_قائمة_جلب_بارسير": "freezerclient.v2.jobs.JobList.get_parser",
    "فريزر_كلاينت_ف_2_جوبس_جوب_قائمة_خذ_اكتيون": "freezerclient.v2.jobs.JobList.take_action",
    "فريزر_كلاينت_ف_2_جوبس_فورمات_جوب": "freezerclient.v2.jobs.format_job",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_أضف_جوب": "freezerclient.v2.sessions.SessionAddJob",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_أضف_جوب_جلب_بارسير": "freezerclient.v2.sessions.SessionAddJob.get_parser",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_أضف_جوب_خذ_اكتيون": "freezerclient.v2.sessions.SessionAddJob.take_action",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_إنشاء": "freezerclient.v2.sessions.SessionCreate",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_إنشاء_جلب_بارسير": "freezerclient.v2.sessions.SessionCreate.get_parser",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_إنشاء_خذ_اكتيون": "freezerclient.v2.sessions.SessionCreate.take_action",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف": "freezerclient.v2.sessions.SessionDelete",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف_جلب_بارسير": "freezerclient.v2.sessions.SessionDelete.get_parser",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف_جوب": "freezerclient.v2.sessions.SessionRemoveJob",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف_جوب_جلب_بارسير": "freezerclient.v2.sessions.SessionRemoveJob.get_parser",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف_جوب_خذ_اكتيون": "freezerclient.v2.sessions.SessionRemoveJob.take_action",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_احذف_خذ_اكتيون": "freezerclient.v2.sessions.SessionDelete.take_action",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_بدء": "freezerclient.v2.sessions.SessionStart",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_بدء_جلب_بارسير": "freezerclient.v2.sessions.SessionStart.get_parser",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_بدء_خذ_اكتيون": "freezerclient.v2.sessions.SessionStart.take_action",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_حدّث": "freezerclient.v2.sessions.SessionUpdate",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_حدّث_جلب_بارسير": "freezerclient.v2.sessions.SessionUpdate.get_parser",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_حدّث_خذ_اكتيون": "freezerclient.v2.sessions.SessionUpdate.take_action",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_شو": "freezerclient.v2.sessions.SessionShow",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_شو_جلب_بارسير": "freezerclient.v2.sessions.SessionShow.get_parser",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_شو_خذ_اكتيون": "freezerclient.v2.sessions.SessionShow.take_action",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_قائمة": "freezerclient.v2.sessions.SessionList",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_قائمة_جلب_بارسير": "freezerclient.v2.sessions.SessionList.get_parser",
    "فريزر_كلاينت_ف_2_سيسيونس_سيسيون_قائمة_خذ_اكتيون": "freezerclient.v2.sessions.SessionList.take_action",
    "فريزر_كلاينت_ف_2_سيسيونس_فورمات_سيسيون": "freezerclient.v2.sessions.format_session",
    "فريزر_كلاينت_ف_2_كلينت_كلينت": "freezerclient.v2.client.Client",
    "فريزر_كلاينت_ف_2_كلينت_كلينت_سيسيون": "freezerclient.v2.client.Client.session",
    "فريزر_كلاينت_ف_2_كلينت_كلينت_فاليدات": "freezerclient.v2.client.Client.validate",
    "فريزر_كلاينت_ف_2_كلينت_كلينت_كلينت_يد": "freezerclient.v2.client.Client.client_id",
    "فريزر_كلاينت_ف_2_كلينت_كلينت_يندبوينت": "freezerclient.v2.client.Client.endpoint",
    "فريزر_كلاينت_ف_2_كلينتس_فورمات_كلينت": "freezerclient.v2.clients.format_client",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_احذف": "freezerclient.v2.clients.ClientDelete",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_احذف_جلب_بارسير": "freezerclient.v2.clients.ClientDelete.get_parser",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_احذف_خذ_اكتيون": "freezerclient.v2.clients.ClientDelete.take_action",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_ريجيستير": "freezerclient.v2.clients.ClientRegister",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_ريجيستير_جلب_بارسير": "freezerclient.v2.clients.ClientRegister.get_parser",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_ريجيستير_خذ_اكتيون": "freezerclient.v2.clients.ClientRegister.take_action",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_شو": "freezerclient.v2.clients.ClientShow",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_شو_جلب_بارسير": "freezerclient.v2.clients.ClientShow.get_parser",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_شو_خذ_اكتيون": "freezerclient.v2.clients.ClientShow.take_action",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_قائمة": "freezerclient.v2.clients.ClientList",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_قائمة_جلب_بارسير": "freezerclient.v2.clients.ClientList.get_parser",
    "فريزر_كلاينت_ف_2_كلينتس_كلينت_قائمة_خذ_اكتيون": "freezerclient.v2.clients.ClientList.take_action",
    "فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير": "freezerclient.v2.managers.base.BaseManager",
    "فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير_إنشاء": "freezerclient.v2.managers.base.BaseManager.create",
    "فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير_احذف": "freezerclient.v2.managers.base.BaseManager.delete",
    "فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير_جلب": "freezerclient.v2.managers.base.BaseManager.get",
    "فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير_حدّث": "freezerclient.v2.managers.base.BaseManager.update",
    "فريزر_كلاينت_ف_2_ماناجيرس_أساس_أساس_ماناجير_قائمة": "freezerclient.v2.managers.base.BaseManager.list",
    "فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير": "freezerclient.v2.managers.actions.ActionManager",
    "فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير_إنشاء": "freezerclient.v2.managers.actions.ActionManager.create",
    "فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير_احذف": "freezerclient.v2.managers.actions.ActionManager.delete",
    "فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير_جلب": "freezerclient.v2.managers.actions.ActionManager.get",
    "فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير_حدّث": "freezerclient.v2.managers.actions.ActionManager.update",
    "فريزر_كلاينت_ف_2_ماناجيرس_اكتيونس_اكتيون_ماناجير_قائمة": "freezerclient.v2.managers.actions.ActionManager.list",
    "فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير": "freezerclient.v2.managers.backups.BackupsManager",
    "فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير_إنشاء": "freezerclient.v2.managers.backups.BackupsManager.create",
    "فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير_احذف": "freezerclient.v2.managers.backups.BackupsManager.delete",
    "فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير_جلب": "freezerclient.v2.managers.backups.BackupsManager.get",
    "فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير_حدّث": "freezerclient.v2.managers.backups.BackupsManager.update",
    "فريزر_كلاينت_ف_2_ماناجيرس_باكوبس_باكوبس_ماناجير_قائمة": "freezerclient.v2.managers.backups.BackupsManager.list",
    "فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير": "freezerclient.v2.managers.jobs.JobManager",
    "فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_إنشاء": "freezerclient.v2.managers.jobs.JobManager.create",
    "فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_إيقاف_جوب": "freezerclient.v2.managers.jobs.JobManager.stop_job",
    "فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_ابورت_جوب": "freezerclient.v2.managers.jobs.JobManager.abort_job",
    "فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_احذف": "freezerclient.v2.managers.jobs.JobManager.delete",
    "فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_بدء_جوب": "freezerclient.v2.managers.jobs.JobManager.start_job",
    "فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_جلب": "freezerclient.v2.managers.jobs.JobManager.get",
    "فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_حدّث": "freezerclient.v2.managers.jobs.JobManager.update",
    "فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_قائمة": "freezerclient.v2.managers.jobs.JobManager.list",
    "فريزر_كلاينت_ف_2_ماناجيرس_جوبس_جوب_ماناجير_قائمة_كل": "freezerclient.v2.managers.jobs.JobManager.list_all",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير": "freezerclient.v2.managers.sessions.SessionManager",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_أضف_جوب": "freezerclient.v2.managers.sessions.SessionManager.add_job",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_إنشاء": "freezerclient.v2.managers.sessions.SessionManager.create",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_احذف": "freezerclient.v2.managers.sessions.SessionManager.delete",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_احذف_جوب": "freezerclient.v2.managers.sessions.SessionManager.remove_job",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_بدء_سيسيون": "freezerclient.v2.managers.sessions.SessionManager.start_session",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_جلب": "freezerclient.v2.managers.sessions.SessionManager.get",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_حدّث": "freezerclient.v2.managers.sessions.SessionManager.update",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_قائمة": "freezerclient.v2.managers.sessions.SessionManager.list",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_قائمة_كل": "freezerclient.v2.managers.sessions.SessionManager.list_all",
    "فريزر_كلاينت_ف_2_ماناجيرس_سيسيونس_سيسيون_ماناجير_نهاية_سيسيون": "freezerclient.v2.managers.sessions.SessionManager.end_session",
    "فريزر_كلاينت_ف_2_ماناجيرس_كلينتس_كلينت_ماناجير": "freezerclient.v2.managers.clients.ClientManager",
    "فريزر_كلاينت_ف_2_ماناجيرس_كلينتس_كلينت_ماناجير_إنشاء": "freezerclient.v2.managers.clients.ClientManager.create",
    "فريزر_كلاينت_ف_2_ماناجيرس_كلينتس_كلينت_ماناجير_احذف": "freezerclient.v2.managers.clients.ClientManager.delete",
    "فريزر_كلاينت_ف_2_ماناجيرس_كلينتس_كلينت_ماناجير_جلب": "freezerclient.v2.managers.clients.ClientManager.get",
    "فريزر_كلاينت_ف_2_ماناجيرس_كلينتس_كلينت_ماناجير_قائمة": "freezerclient.v2.managers.clients.ClientManager.list",
    "فريزر_كلاينت_كلينت_كلينت": "freezerclient.client.Client",
    "فريزر_كلاينت_وتيلس_إنشاء_هيديرس_فور_ريكويست": "freezerclient.utils.create_headers_for_request",
    "فريزر_كلاينت_وتيلس_بريبار_سيرتش": "freezerclient.utils.prepare_search",
    "فريزر_كلاينت_وتيلس_تشيك_ابي_فيرسيون": "freezerclient.utils.check_api_version",
    "فريزر_كلاينت_وتيلس_جلب_كلينت_كلاس": "freezerclient.utils.get_client_class",
    "فريزر_كلاينت_وتيلس_جلب_كلينت_ينستانك": "freezerclient.utils.get_client_instance",
    "فريزر_كلاينت_وتيلس_دوك_فروم_جسون_ملف": "freezerclient.utils.doc_from_json_file",
    "فريزر_كلاينت_وتيلس_مخزّن_بروبيرتي": "freezerclient.utils.CachedProperty",
    "فريزر_كلاينت_وتيلس_ناميسباك": "freezerclient.utils.Namespace",
    "فريزر_كلاينت_وتيلس_ناميسباك_جيتاتر": "freezerclient.utils.Namespace.getattr",
    "فريزر_كلاينت_وتيلس_ناميسباك_ديلاتر": "freezerclient.utils.Namespace.delattr",
    "فريزر_كلاينت_وتيلس_ناميسباك_سيتاتر": "freezerclient.utils.Namespace.setattr",
    "فريزر_كلاينت_وتيلس_ناميسباك_فروم_تسلسل": "freezerclient.utils.Namespace.from_sequence",
    "فريزر_كلاينت_وتيلس_ناميسباك_فروم_مابينج": "freezerclient.utils.Namespace.from_mapping",
    "فريزر_كلاينت_وتيلس_ناميسباك_فروم_وبجيكت": "freezerclient.utils.Namespace.from_object",
    "فريزر_كلاينت_وتيلس_ناميسباك_هاساتر": "freezerclient.utils.Namespace.hasattr",
    "فريزر_كلاينت_وسك_بلوجين_بويلد_خيار_بارسير": "freezerclient.osc.plugin.build_option_parser",
    "فريزر_كلاينت_وسك_بلوجين_ماك_كلينت": "freezerclient.osc.plugin.make_client",
    "فريزر_كلاينت_يكسيبتيونس_ابي_كلينت_استثناء": "freezerclient.exceptions.ApiClientException",
    "فريزر_كلاينت_يكسيبتيونس_ابي_كلينت_استثناء_جلب_ميساج_فروم_ابي_ريسبونس": "freezerclient.exceptions.ApiClientException.get_message_from_api_response",
    "فريزر_كلاينت_يكسيبتيونس_ابي_كلينت_استثناء_جلب_ميساج_فروم_ريسبونس": "freezerclient.exceptions.ApiClientException.get_message_from_response",
}

FREEZERCLIENT_CONSTS = {
    "فريزر_كلاينت_ف_2_كلينت_فريزير_سيرفيك_TYPE": "freezerclient.v2.client.FREEZER_SERVICE_TYPE",
    "فريزر_كلاينت_وسك_بلوجين_API_NAME": "freezerclient.osc.plugin.API_NAME",
    "فريزر_كلاينت_وسك_بلوجين_API_فيرسيون_خيار": "freezerclient.osc.plugin.API_VERSION_OPTION",
    "فريزر_كلاينت_وسك_بلوجين_افتراضي_API_فيرسيون": "freezerclient.osc.plugin.DEFAULT_API_VERSION",
}

IMPORT_MODULES = ['freezerclient', 'freezerclient.base', 'freezerclient.client', 'freezerclient.exceptions', 'freezerclient.osc.plugin', 'freezerclient.shell', 'freezerclient.utils', 'freezerclient.v2.actions', 'freezerclient.v2.backups', 'freezerclient.v2.client', 'freezerclient.v2.clients', 'freezerclient.v2.jobs', 'freezerclient.v2.managers.actions', 'freezerclient.v2.managers.backups', 'freezerclient.v2.managers.base', 'freezerclient.v2.managers.clients', 'freezerclient.v2.managers.jobs', 'freezerclient.v2.managers.sessions', 'freezerclient.v2.sessions']
IMPORT_CHECK = r"(?<![\w.])(?:freezerclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FREEZERCLIENT_HELP = [
    "# freezerclient - مكتبة freezerclient للغة APL",
]

_FREEZERCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _freezerclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FREEZERCLIENT_CONSTS:
        return FREEZERCLIENT_CONSTS[word]
    if word in FREEZERCLIENT_FUNCS:
        return FREEZERCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FREEZERCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FREEZERCLIENT_TOKEN.sub(_freezerclient_replace, text)
