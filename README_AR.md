# InternTrack — النسخة الموحّدة للواجهة والـ Backend

## تشغيل المشروع على Windows

افتح PowerShell داخل مجلد `InternTrack` ونفّذ الأوامر التالية:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m flask --app run seed
.\.venv\Scripts\python.exe run.py
```

إذا ظهرت رسالة أن بيانات Demo موجودة بالفعل، فهذا طبيعي ولا تحتاج لإعادة إنشاء الحسابات. افتح `http://127.0.0.1:5000`. اترك نافذة PowerShell مفتوحة أثناء استخدام الموقع.

إذا لم يكن مجلد `.venv` موجودًا، أنشئ البيئة وثبّت المكتبات أولًا:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

إذا واجهت مشكلة في تنزيل المكتبات من PyPI، يمكن تجربة mirror بديل:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple --timeout 120 --retries 5
```

## حسابات العرض التجريبية

كلمة المرور لجميع الحسابات التجريبية: `123456`

| Role | Email |
|---|---|
| Student | student@interntrack.com |
| Training Coordinator | coordinator@interntrack.com |
| University Supervisor | university@interntrack.com |
| Company Supervisor | company@interntrack.com |

هذه حسابات للعرض المحلي فقط؛ غيّر كلمات المرور واحذف الحسابات التجريبية قبل أي نشر عام.

## الواجهات التي تم توحيد تصميمها

- Login وStudent Registration بنفس الهوية البصرية للواجهة الرئيسية (Dark navy / Purple).
- Student Dashboard: ملخص الطلبات وحالاتها.
- Company Supervisor Dashboard: المتدربون، تسجيل الحضور، وإرسال التقييم.
- Coordinator / University Supervisor Dashboard: مراجعة الطلبات، إنشاء الفرص، ومراجعة التقييمات.
- الواجهة العامة الأصلية موجودة كما هي في `/site/`، وتشمل Home وTracks وCompanies وHow it works.

## CV والتقديم

من صفحة Tracks العامة، افتح تفاصيل الفرصة وأرفق CV بصيغة PDF أو DOC أو DOCX. يتم التحقق من امتداد الملف وبصمته الأساسية، وتخزينه باسم عشوائي داخل `instance/cv_uploads` خارج مجلد الملفات العامة. حد الرفع مضبوط في إعدادات التطبيق. يتطلب التقديم تسجيل الدخول كطالب.

## الوظائف الموجودة في نسخة MVP

- تسجيل الطالب وتسجيل الدخول والخروج.
- صلاحيات أساسية حسب الدور.
- عرض فرص التدريب والشركات من قاعدة البيانات على الواجهة العامة.
- التقديم على فرصة مع رفع CV.
- منع تكرار التقديم لنفس الفرصة.
- منع قبول/تقديم تدريب آخر عند وجود تدريب مقبول أو نشط وفق قواعد النسخة الحالية.
- إنشاء فرصة تدريب من حساب Training Coordinator.
- قبول/رفض الطلبات وإنشاء TrainingPeriod عند القبول.
- تسجيل الحضور اليومي من Company Supervisor.
- إرسال تقييم من مشرف الشركة واعتماده من University Supervisor.

## ملاحظات تقنية وأمنية

- كلمات المرور مخزنة كـ Hash باستخدام Werkzeug.
- CSRF protection مفعّلة على نماذج POST وطلبات التقديم عبر API.
- يوجد Rate limiting لمحاولات Login وRegistration.
- ملفات CV ليست داخل `static` ولا يمكن فتحها مباشرة برابط عام.
- غيّر `SECRET_KEY` في متغيرات البيئة قبل النشر، وفعّل `SESSION_COOKIE_SECURE=true` عند استخدام HTTPS.
- Rate limiter الحالي يعتمد على الذاكرة؛ عند تشغيل أكثر من instance يلزم تخزين مشترك مثل Redis.
- هذه نسخة MVP تعليمية وليست Production-ready؛ يلزم استكمال الاختبارات، إدارة السعة، pagination، مراقبة الأخطاء، النسخ الاحتياطي، ومراجعة الصلاحيات قبل النشر العام.

## هيكل المشروع

- `app/models.py`: Models وقاعدة البيانات.
- `app/routes/`: Auth وStudent وCompany وCoordinator وAPI.
- `app/templates/`: صفحات تسجيل الدخول والتسجيل ولوحات التحكم.
- `app/static/site/`: ملفات الواجهة العامة الأصلية.
- `app/static/css/app-ui.css`: تنسيق صفحات النظام الداخلية.
- `instance/cv_uploads/`: ملفات CV المرفوعة محليًا (ينشأ تلقائيًا).
- `run.py`: تشغيل Flask وأوامر CLI.

---

## تحديث توافق السيناريو والرسومات

تم ضبط تدفق النظام ليتوافق مع قواعد العمل الموضحة في عرض المشروع:

1. يمكن للطالب التقديم على أكثر من Internship مختلف، مع منع تكرار التقديم على نفس الفرصة.
2. لا يتم منع الطالب من إرسال طلبات أخرى لمجرد وجود طلب مقبول؛ يتم تطبيق شرط التدريب الواحد عند قبول الطلب بواسطة Training Coordinator.
3. لا يقبل النظام طلبًا لفرصة مغلقة أو وصلت إلى السعة المحددة.
4. قبول الطلب ينشئ TrainingPeriod واحدًا بحالة `NotStarted`.
5. يبدأ الطالب التدريب صراحةً من Student Dashboard؛ عندها تتحول الحالة إلى `Active` ويتم تحديد تاريخ البداية والنهاية.
6. تسجيل الحضور متاح أثناء التدريب النشط فقط، ولا يسمح بتسجيل أكثر من سجل حضور لنفس التدريب في نفس اليوم.
7. لا يمكن إرسال Final Evaluation إلا بعد مرور تاريخ نهاية التدريب.
8. يراجع University Supervisor التقييم؛ الموافقة تحول Evaluation إلى `Approved` وTrainingPeriod إلى `Completed`.
9. يمكن إرجاع التقييم بحالة `NeedsRevision`. عند إعادة الإرسال يتم تحديث نفس سجل Evaluation دون إنشاء تقييم أو TrainingPeriod جديد.
10. يظل CV upload وربط الملف بالطلب وعرضه وتنزيله متاحًا كما كان.

### تشغيل النسخة بعد استبدال الملفات

- احتفظ بمجلد `.venv` الحالي إن كنت تستبدل ملفات المشروع فوق النسخة القديمة.
- احتفظ بنسخة احتياطية من `instance/interntrack.db` قبل التشغيل.
- شغّل من مجلد المشروع:

```powershell
.\.venv\Scripts\python.exe run.py
```

لا يتطلب هذا التحديث إضافة أعمدة جديدة إلى قاعدة البيانات. التغيير في TrainingPeriod الافتراضي يؤثر على سجلات التدريب الجديدة؛ السجلات القديمة تحتفظ بحالاتها الحالية.
