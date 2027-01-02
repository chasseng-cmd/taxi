# تكسي بنات النجف

1. Firebase: مشروع جديد، ثم Authentication ← Email/Password، ثم Firestore.
2. الصق محتوى `firestore.rules` في Firestore ← Rules واضغط Publish.
3. Project settings ← Web app: انسخ الإعدادات إلى `config.js`.
4. ارفع الملفات إلى GitHub Pages، وأضف عنوان الموقع في Authentication ← Settings ← Authorized domains.
5. سجّل حسابك من التطبيق، وانسخ رمزه (User UID) من Firebase > Authentication > Users، ثم أنشئ في Firestore مجموعة `admins` ووثيقة اسمها هذا الرمز. افتح التطبيق مرة ثانية تظهر لوحة الإدارة.
