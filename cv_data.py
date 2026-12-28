"""CV content (2026) for Mohammad Hasan Kaman — EN / FA / AR.

Single source of truth for the PDF CV (generate_cv.py -> portfolio/cv_pdf.py).
Updated 2026-12-17 after the public launch of Kamand v6.2.36 and
Kaman AI Translator v3.6.18.
"""

DATA = {'en': {'file': 'Mohammad_Hasan_Kaman_CV.pdf',
        'rtl': False,
        'name': 'Mohammad Hasan Kaman',
        'role': 'Full-Stack Developer (Remote)',
        'contact': 'mohammadhasankaman@gmail.com   |   Germany (Remote)   |   Portfolio: mhkaman.com',
        'links': 'linkedin.com/in/kaman-programmer    |    github.com/Mohammad-Hasan-Kaman    |    '
                 't.me/mohakap',
        'summary': 'Self-taught Full-Stack Developer with strong foundations in Python, C# and JavaScript, '
                   'and 4 years of hands-on experience shipping production-ready software — from AI-driven '
                   'clinical screening pipelines, LLM streaming diagnostics and encrypted desktop messengers '
                   'to Django platforms deployed on Linux VPS with nginx and gunicorn. Passionate about '
                   'solving algorithmic and system-level problems and building database-driven platforms. '
                   'Currently completing secondary education (expected graduation mid-2028) while '
                   'freelancing for international clients. Seeking remote backend or full-stack roles in '
                   'collaborative teams.',
        'core': ['Backend Development & Automation',
                 'API Integration & Management (REST & LLM)',
                 'Database Design & Architecture',
                 'AI Application Development (LLM APIs & Streaming)',
                 'Web Application Architecture',
                 'Network Infrastructure & Troubleshooting'],
        'sections': [('Professional Projects',
                      [('Kamand — Open-Source Windows Media Downloader',
                        '2026  ·  Open Source  ·  v6.2.36',
                        'Electron/Node.js desktop downloader with dedicated in-app sections for 21 popular '
                        'platforms and reach to more than 1,700 sites: download queue, pause/resume, '
                        'simultaneous downloads managed automatically by default, or a fixed number '
                        'from 1 to 6 in Settings, multi-connection direct downloads, history, and '
                        'quality, audio-only and video-only choices. It bypasses sanctions and filtering by '
                        'itself for its own downloads, so no separate VPN is needed; it is a media '
                        'downloader, not a VPN. GPL-3.0.'),
                       ('Kaman AI Translator — Whole-Book PDF & EPUB Translation',
                        '2024 — 2026  ·  Open Source  ·  v3.6.18',
                        'Trilingual (Persian, English, Arabic) PyQt6 desktop studio that translates complete '
                        'PDF/EPUB books in twelve directions across Persian, English, Arabic and French — '
                        'page by page or fully unattended. Per-book structure templates, a QC review loop, '
                        'pause/resume with every finished page saved immediately, and API keys encrypted '
                        'with Windows DPAPI. Engines: Google Gemini, Anthropic Claude, or any '
                        'OpenAI-compatible server. No separate VPN is needed. GPL-3.0.'),
                       ('Agent Stream Doctor — LLM Streaming Diagnostics',
                        '2025 — 2026  ·  Open Source  ·  v0.2.2',
                        'Zero-dependency Python toolkit that diagnoses why an LLM stream returns nothing: '
                        'reasoning-only responses, missing finish_reason, malformed SSE framing and '
                        'truncated tool calls. Twelve named checks with explanations, a tolerant parser that '
                        'turns malformed input into findings instead of exceptions, JSON output for CI and a '
                        'clean library API.'),
                       ('AI Counseling Widget — Intake & Consultant Matching',
                        '2024  ·  Freelance  ·  Live at kahaai.ir  ·  v2.0.0',
                        'Multi-tenant AI intake system for counselling centres, shipped as a Persian RTL '
                        'chat widget embedded with a single script tag. Runs a conversational intake, the '
                        'GHQ-28 wellbeing screen, clinical concept extraction from free text and a '
                        'self-re-weighting consultant matching engine. No hosted LLM, no per-message cost, '
                        'no visitor data leaving the server.'),
                       ('AI Counseling Bot — Telegram Intake',
                        '2024 — 2026  ·  Freelance  ·  v1.1.0',
                        'The same clinical intake intelligence as a Telegram bot: a 12-state guided '
                        'conversation, the GHQ-28 wellbeing screen and a SpiralMatchEngine that re-weights '
                        'itself from panel feedback. Admins run statistics, Excel import/export, broadcasts '
                        'and engine training from inside the chat. No external API, no cloud LLM.'),
                       ('Kaman Portfolio — Trilingual Django Portfolio & CV Generator',
                        '2024 — 2026  ·  Personal  ·  Live at mhkaman.com  ·  v1.0.0',
                        'The portfolio behind this CV: a trilingual (EN/FA/AR) Django site where every page '
                        'is editable from the Django admin, with a trilingual PDF CV generator that shapes '
                        'RTL text with HarfBuzz, privacy-friendly server-side analytics, and sitemap, '
                        'robots.txt and llms.txt built in.'),
                       ('Kaman Messenger — Encrypted Real-Time Chat',
                        '2022 — 2023  ·  Personal  ·  v7.0.1',
                        'Real-time encrypted messenger built completely from scratch: raw TCP sockets, AES '
                        '(Fernet) encryption, bcrypt authentication, rate limiting and SQLite storage, with '
                        'a CustomTkinter GUI. Ships as a client and a server executable.'),
                       ('Dr-Kaman Site — Multimedia Archive (Django)',
                        '2023 — 2024  ·  Client Project  ·  Live at drkaman.ir  ·  v1.1.0',
                        'Django-based CMS with secure user authentication and SQLite storage, multi-format '
                        'media management (video/audio playback) and dynamic categorized content delivery, '
                        'deployed with nginx and gunicorn on a Linux VPS.'),
                       ('Planikaa Portal — Educational Platform (Django)',
                        '2023  ·  Client Project  ·  v10.0.0',
                        'Django educational platform for exam and competition analysis: visual dashboards, '
                        'an educational blog, a review and feedback system, Jalali (Persian) calendar '
                        'support and django-allauth accounts. SQLite storage.'),
                       ('Kaman Web Browser — Desktop Web Browser',
                        '2023  ·  Personal  ·  v1.1.0',
                        'A desktop web browser built in C# on the Edge WebView2 (Chromium) engine: tabbed '
                        'navigation, address bar with search fallback, back/forward history, bookmarks and a '
                        'native Windows shell around a real browser engine.'),
                       ('Kaman AI Chat — Desktop Chat Assistant (C#)',
                        '2023  ·  Personal  ·  v1.1.0',
                        'C# WinForms chat assistant running DeepSeek models via the OpenModel API, with '
                        'voice output through the Windows built-in text-to-speech engine. The API key is '
                        'resolved at runtime from an environment variable, app.config or a per-user settings '
                        'file — never baked into the source. Single dependency-free .exe.'),
                       ('Quran Group Bot — Serverless Bale Bot',
                        '2023  ·  Personal  ·  v1.2.1',
                        'Serverless bot for weekly Quran juz reading groups on Bale Messenger: Cloudflare '
                        'Workers + KV, cron-scheduled posts, rotating juz assignment and a weekly hadith. No '
                        'server, no hosting bill.')]),
                     ('Technical Skills',
                      [('Programming Languages', '', 'Python, C#, JavaScript, HTML, CSS'),
                       ('Frameworks & Libraries',
                        '',
                        'Django, FastAPI, Windows Forms, Edge WebView2, PyQt6, CustomTkinter, yt-dlp, '
                        'django-allauth, jdatetime'),
                       ('Databases',
                        '',
                        'SQLite, SQL, Cloudflare KV, Jalali (Persian) calendar via jdatetime'),
                       ('AI & LLM Engineering',
                        '',
                        'Gemini API, OpenAI-compatible APIs, DeepSeek, SSE Streaming, Tool Calling, GHQ-28 '
                        'screening, concept extraction, PDF/EPUB processing'),
                       ('Tools & Infrastructure',
                        '',
                        'Git, nginx, gunicorn, Linux VPS, Cloudflare Workers/KV, REST APIs, Docker'),
                       ('Networking & Security',
                        '',
                        'TCP Sockets, AES/Fernet encryption, bcrypt, rate limiting, proxy configuration, '
                        'Network+ concepts')]),
                     ('Education',
                      [('Secondary Education (High School)',
                        'Expected Graduation: Mid-2028',
                        'Data Structures & Algorithms  ·  Machine Learning Fundamentals (freeCodeCamp '
                        'Track)  ·  Advanced Mathematics, Logic and Statistics  ·  Networking Concepts '
                        '(Network+ Preparation)')]),
                     ('Languages',
                      [('Persian (Farsi)', '', 'Native'),
                       ('Arabic', '', 'Fluent — strong communication and understanding'),
                       ('English',
                        '',
                        'Upper-Intermediate (technical documentation & professional communication)')])]},
 'fa': {'file': 'Mohammad_Hasan_Kaman_CV_fa.pdf',
        'rtl': True,
        'name': 'محمد حسن کمن',
        'role': 'توسعه\u200cدهنده فول\u200cاستک (دورکاری)',
        'contact': 'mohammadhasankaman@gmail.com   |   آلمان (دورکاری)   |   نمونه\u200cکار: mhkaman.com',
        'links': 'linkedin.com/in/kaman-programmer    |    github.com/Mohammad-Hasan-Kaman    |    '
                 't.me/mohakap',
        'summary': 'توسعه\u200cدهنده فول\u200cاستکِ خودآموخته با پایه\u200cای قوی در پایتون، سی\u200cشارپ و '
                   'جاوااسکریپت و ۴ سال تجربه عملی در ساخت نرم\u200cافزارهای آمادهٔ پروداکشن — از خط '
                   'لوله\u200cهای غربال بالینی مبتنی بر هوش مصنوعی، ابزارهای تشخیص خطای استریم LLM و '
                   'پیام\u200cرسان\u200cهای رمزنگاری\u200cشده تا پلتفرم\u200cهای جنگو مستقر روی سرور لینوکس '
                   'با nginx و gunicorn. علاقه\u200cمند به حل مسائل الگوریتمی و سطح-سیستم و ساخت '
                   'پلتفرم\u200cهای دیتابیس\u200cمحور. در حال تکمیل تحصیلات متوسطه (فراغت: اواسط ۲۰۲۸) و '
                   'همکاری با مشتریان بین\u200cالمللی به\u200cصورت فریلنس. جویای نقش\u200cهای دورکار '
                   'بک\u200cاند یا فول\u200cاستک در تیم\u200cهای همکار.',
        'core': ['توسعه بک\u200cاند و اتوماسیون',
                 'یکپارچه\u200cسازی و مدیریت API (REST و LLM)',
                 'طراحی و معماری پایگاه داده',
                 'توسعه اپلیکیشن\u200cهای هوش مصنوعی (LLM و Streaming)',
                 'معماری اپلیکیشن وب',
                 'زیرساخت شبکه و عیب\u200cیابی'],
        'sections': [('پروژه\u200cهای حرفه\u200cای',
                      [('کمند — دانلودر رسانهٔ متن\u200cباز ویندوز',
                        '۲۰۲۶  ·  متن\u200cباز  ·  نسخهٔ 6.2.36',
                        'دانلودر دسکتاپ با بخش اختصاصی ۲۱ سکوی محبوب و دسترسی به بیش از ۱۷۰۰ سایت: صف '
                        'دانلود، توقف و ادامه، دانلودهای هم\u200cزمان به\u200cصورت خودکار، یا تعداد ثابت ۱ تا ۶ در تنظیمات، دانلود مستقیم چنداتصاله، تاریخچه و '
                        'انتخاب کیفیت، فقط صدا و فقط ویدیو. تحریم و فیلترینگ را برای دانلودهای خودش دور '
                        'می\u200cزند و به VPN جدا نیاز ندارد؛ دانلودر رسانه است، نه VPN. GPL-3.0.'),
                       ('مترجم هوش مصنوعی کمن — ترجمهٔ کامل کتاب PDF و EPUB',
                        '۲۰۲۴ تا ۲۰۲۶  ·  متن\u200cباز  ·  نسخهٔ 3.6.18',
                        'برنامهٔ دسکتاپ سه\u200cزبانه (فارسی، انگلیسی، عربی) با PyQt6 که کتاب کامل PDF و '
                        'EPUB را در دوازده جهت میان فارسی، انگلیسی، عربی و فرانسوی ترجمه می\u200cکند؛ '
                        'صفحه\u200cبه\u200cصفحه یا کاملاً خودکار. قالب ساختار هر کتاب، بازبینی کیفیت، توقف و '
                        'ادامه با ذخیرهٔ فوری هر صفحهٔ تمام\u200cشده و کلید API رمزنگاری\u200cشده با DPAPI '
                        'ویندوز. موتورها: Gemini گوگل، Claude انتروپیک یا هر سرور سازگار با OpenAI. به VPN '
                        'جدا نیاز ندارد. GPL-3.0.'),
                       ('ایجنت استریم داکتر — تشخیص خطای استریم LLM',
                        '۲۰۲۵ — ۲۰۲۶  ·  متن\u200cباز  ·  v0.2.2',
                        'جعبه\u200cابزار پایتونی بدون وابستگی که علت خالی بودن پاسخ استریم LLM را تشخیص '
                        'می\u200cدهد: پاسخ\u200cهای فقط-استدلالی، فقدان finish_reason، فریم\u200cبندی خراب '
                        'SSE و فراخوانی ابزار ناقص. ۱۲ بررسی نام\u200cگذاری\u200cشده با توضیح، پارسر مقاوم '
                        'که ورودی خراب را به یافته تبدیل می\u200cکند نه استثنا، خروجی JSON برای CI و API '
                        'کتابخانه\u200cای تمیز.'),
                       ('ویجت مشاورهٔ هوشمند — پذیرش و تطبیق مشاور',
                        '۲۰۲۴ — ۲۰۲۶  ·  فریلنس  ·  زنده در kahaai.ir  ·  v2.0.0',
                        'سامانهٔ پذیرش هوشمند چندمستاجری برای مراکز مشاوره، به\u200cشکل ویجت چت فارسی و '
                        'راست\u200cچین که با یک تگ اسکریپت روی هر سایتی می\u200cنشیند. پذیرش مکالمه\u200cای، '
                        'تست سلامت GHQ-28، استخراج مفاهیم بالینی از متن آزاد و موتور تطبیق مشاورِ خودتنظیم '
                        'را اجرا می\u200cکند. بدون LLM ابری، بدون هزینهٔ هر پیام و بدون خروج دادهٔ مراجع از '
                        'سرور.'),
                       ('ربات مشاورهٔ هوشمند — پذیرش روی تلگرام',
                        '۲۰۲۴  ·  فریلنس  ·  v1.1.0',
                        'همان هوش پذیرش بالینی، این بار به\u200cشکل ربات تلگرام: گفتگوی '
                        'هدایت\u200cشده با ۱۲ وضعیت، تست GHQ-28 و موتور SpiralMatchEngine که از بازخورد پنل '
                        'خودش را بازتنظیم می\u200cکند. مدیران آمار، ورود/خروج اکسل، پیام همگانی و آموزش '
                        'موتور را از داخل گفتگو انجام می\u200cدهند. بدون API خارجی، بدون LLM ابری.'),
                       ('پورتفولیوی کمن — سایت سه\u200cزبانهٔ جنگو و تولیدکنندهٔ CV',
                        '۲۰۲۴ — ۲۰۲۶  ·  شخصی  ·  زنده در mhkaman.com  ·  v1.0.0',
                        'پورتفولیویی که همین رزومه در آن قرار دارد: سایت سه\u200cزبانهٔ (انگلیسی/فارسی/عربی) '
                        'جنگو که همهٔ صفحه\u200cهایش از پنل ادمین قابل ویرایش است، به\u200cهمراه تولیدکنندهٔ '
                        'CV سه\u200cزبانهٔ PDF با شکل\u200cدهی متن راست\u200cبه\u200cچپ توسط HarfBuzz، تحلیل '
                        'حریم\u200cخصوصی سمت سرور و sitemap، robots.txt و llms.txt آماده.'),
                       ('پیام\u200cرسان کمن — گفتگوی رمزنگاری\u200cشده بلادرنگ',
                        '۲۰۲۲ — ۲۰۲۳  ·  شخصی  ·  v7.0.1',
                        'پیام\u200cرسان رمزنگاری\u200cشدهٔ بلادرنگ که کاملاً از صفر ساخته شده: سوکت TCP خام، '
                        'رمزنگاری AES (Fernet)، احراز هویت bcrypt، محدودسازی نرخ و پایگاه داده SQLite — با '
                        'رابط CustomTkinter. به\u200cصورت اجرایی کلاینت و سرور منتشر می\u200cشود.'),
                       ('سایت دکتر کمن — آرشیو چندرسانه\u200cای (جنگو)',
                        '۲۰۲۳ — ۲۰۲۴  ·  پروژه مشتری  ·  زنده در drkaman.ir  ·  v1.1.0',
                        'پلتفرم CMS مبتنی بر جنگو با احراز هویت امن و ذخیره\u200cسازی SQLite، مدیریت رسانه '
                        'چندقالبه (پخش ویدیو/صوت) و ارائهٔ محتوای پویا و دسته\u200cبندی\u200cشده، مستقر با '
                        'nginx و gunicorn روی سرور لینوکسی.'),
                       ('پورتال پلنیکا — پلتفرم آموزشی (جنگو)',
                        '۲۰۲۳  ·  پروژه مشتری  ·  v10.0.0',
                        'پلتفرم آموزشی جنگو برای تحلیل آزمون\u200cها و مسابقات: داشبوردهای بصری، وبلاگ '
                        'آموزشی، سیستم نظرات و بازخورد، پشتیبانی از تقویم هجری شمسی و حساب\u200cهای '
                        'django-allauth. ذخیره\u200cسازی با SQLite.'),
                       ('مرورگر وب کمن — مرورگر دسکتاپ',
                        '۲۰۲۳  ·  شخصی  ·  v1.1.0',
                        'مرورگر وب دسکتاپی ساخته\u200cشده با C# روی موتور Edge WebView2 (Chromium): ناوبری '
                        'با زبانه\u200cها، نوار آدرس با جست\u200cوجوی جایگزین، تاریخچهٔ رفت\u200cوبرگشت، '
                        'نشانک\u200cها و پوستهٔ بومی ویندوز دور یک موتور مرورگر واقعی.'),
                       ('چت هوشمند کمن — دستیار گفتگوی دسکتاپ (C#)',
                        '۲۰۲۳  ·  شخصی  ·  v1.1.0',
                        'دستیار گفتگوی دسکتاپ با C# و WinForms که مدل\u200cهای DeepSeek را از طریق OpenModel '
                        'API اجرا می\u200cکند و پاسخ را با موتور گفتار داخلی ویندوز می\u200cخواند. کلید API '
                        'در زمان اجرا از متغیر محیطی، app.config یا فایل تنظیمات کاربر خوانده می\u200cشود — '
                        'هرگز در سورس قرار نمی\u200cگیرد. یک فایل اجرایی مستقل و بدون وابستگی.'),
                       ('ربات گروه قرآن — ربات بدون سرور بله',
                        '۲۰۲۳  ·  شخصی  ·  v1.2.1',
                        'ربات بدون سرور برای گروه\u200cهای هفتگی قرائت جزء قرآن در پیام\u200cرسان بله — '
                        'Cloudflare Workers و KV با زمان\u200cبندی کرون، نوبت\u200cبندی چرخشی جزء و حدیث '
                        'هفتگی. بدون سرور و بدون فاکتور هاستینگ.')]),
                     ('مهارت\u200cهای فنی',
                      [('زبان\u200cهای برنامه\u200cنویسی', '', 'Python، C#، JavaScript، HTML، CSS'),
                       ('فریم\u200cورک\u200cها و کتابخانه\u200cها',
                        '',
                        'Django، FastAPI، Windows Forms، Edge WebView2، PyQt6، CustomTkinter، yt-dlp، '
                        'django-allauth، jdatetime'),
                       ('پایگاه داده', '', 'SQLite، SQL، Cloudflare KV، تقویم هجری شمسی با jdatetime'),
                       ('مهندسی هوش مصنوعی و LLM',
                        '',
                        'Gemini API، APIهای سازگار با OpenAI، DeepSeek، SSE Streaming، Tool Calling، غربال '
                        'GHQ-28، استخراج مفهوم، پردازش PDF/EPUB'),
                       ('ابزارها و زیرساخت',
                        '',
                        'Git، nginx، gunicorn، لینوکس VPS، Cloudflare Workers/KV، REST API'),
                       ('شبکه و امنیت',
                        '',
                        'سوکت TCP، رمزنگاری AES/Fernet، bcrypt، محدودسازی نرخ، پیکربندی پراکسی، مفاهیم '
                        'Network+')]),
                     ('تحصیلات',
                      [('تحصیلات متوسطه (دبیرستان)',
                        'فراغت متوقع: اواسط ۲۰۲۸',
                        'ساختار داده و الگوریتم\u200cها  ·  مبانی یادگیری ماشین (freeCodeCamp)  ·  ریاضیات '
                        'پیشرفته، منطق و آمار  ·  مفاهیم شبکه (Network+)')]),
                     ('زبان\u200cها',
                      [('فارسی', '', 'زبان مادری'),
                       ('عربی', '', 'مسلط — ارتباط و درک قوی'),
                       ('انگلیسی', '', 'بالاتر از متوسط (مستندات فنی و ارتباط حرفه\u200cای)')])]},
 'ar': {'file': 'Mohammad_Hasan_Kaman_CV_ar.pdf',
        'rtl': True,
        'name': 'محمد حسن كمن',
        'role': 'مطوّر برمجيات متكاملة (عن بُعد)',
        'contact': 'mohammadhasankaman@gmail.com   |   ألمانيا (عن بُعد)   |   الأعمال: mhkaman.com',
        'links': 'linkedin.com/in/kaman-programmer    |    github.com/Mohammad-Hasan-Kaman    |    '
                 't.me/mohakap',
        'summary': 'مطوّر برمجيات متكاملة متعلّم ذاتياً بأساس متين في Python و C# و JavaScript وأربع سنوات '
                   'من الخبرة العملية في بناء برمجيات جاهزة للإنتاج — من خطوط فحص سريري مدعومة بالذكاء '
                   'الاصطناعي، وأدوات تشخيص بث LLM، ورسائل مشفّرة سطح المكتب، إلى منصات Django المنشورة على '
                   'خوادم Linux مع nginx و gunicorn. شغوف بحل المشكلات الخوارزمية ومستوى النظام وبناء منصات '
                   'قائمة على قواعد البيانات. أُكمل حالياً التعليم الثانوي (التخرج المتوقع منتصف ٢٠٢٨) وأعمل '
                   'مستقلاً مع عملاء دوليين. أبحث عن أدوار خلفية أو متكاملة عن بُعد ضمن فرق تعاونية.',
        'core': ['تطوير الواجهات الخلفية والأتمتة',
                 'تكامل وإدارة واجهات البرمجة (REST و LLM)',
                 'تصميم وهندسة قواعد البيانات',
                 'تطوير تطبيقات الذكاء الاصطناعي (LLM والبث)',
                 'هندسة تطبيقات الويب',
                 'البنية التحتية للشبكات واستكشاف الأخطاء'],
        'sections': [('المشاريع المهنية',
                      [('Kamand — منزّل وسائط مفتوح المصدر لنظام ويندوز',
                        '2026  ·  مفتوح المصدر  ·  الإصدار 6.2.36',
                        'منزّل سطح مكتب بأقسام مخصّصة داخل التطبيق لـ21 منصّة شائعة ووصول إلى أكثر من 1,700 '
                        'موقع: قائمة تنزيل، إيقاف واستئناف، تنزيلات متزامنة تُدار تلقائياً بشكل افتراضي، أو بعدد ثابت من 1 إلى 6 في الإعدادات، تنزيل مباشر متعدّد '
                        'الاتصالات، سجلّ، وخيارات الجودة والصوت فقط والفيديو فقط. يتجاوز العقوبات والحجب '
                        'بنفسه لتنزيلاته، فلا حاجة إلى VPN منفصل؛ إنه منزّل وسائط وليس VPN. GPL-3.0.'),
                       ('Kaman AI Translator — ترجمة كتب PDF وEPUB كاملة',
                        '2024 — 2026  ·  مفتوح المصدر  ·  الإصدار 3.6.18',
                        'تطبيق سطح مكتب ثلاثي اللغة (الفارسية والإنجليزية والعربية) بـPyQt6 يترجم كتب PDF '
                        'وEPUB كاملة في اثني عشر اتجاهًا بين الفارسية والإنجليزية والعربية والفرنسية، صفحةً '
                        'صفحة أو تلقائيًا بالكامل. قوالب بنية لكل كتاب، ومراجعة جودة، وإيقاف واستئناف مع حفظ '
                        'فوري لكل صفحة منتهية، ومفاتيح API مشفّرة بـDPAPI في ويندوز. المحرّكات: Gemini من '
                        'Google أو Claude من Anthropic أو أي خادم متوافق مع OpenAI. لا حاجة إلى VPN منفصل. '
                        'GPL-3.0.'),
                       ('Agent Stream Doctor — تشخيص بث LLM',
                        '٢٠٢٥ — ٢٠٢٦  ·  مفتوح المصدر  ·  v0.2.2',
                        'عدة Python بدون تبعيات تشخّص سبب عودة بث LLM فارغاً: الردود الاستدلالية فقط، غياب '
                        'finish_reason، تلف إطارات SSE واستدعاءات الأدوات المبتورة. اثنا عشر فحصاً مسمّاة مع '
                        'شرح، ومحلّل متسامٍ يحوّل المدخلات التالفة إلى اكتشافات بدل استثناءات، ومخرج JSON '
                        'للاستخدام في CI، وواجهة مكتبة نظيفة.'),
                       ('أداة مشورة ذكية — الاستقبال ومطابقة المستشارين',
                        '٢٠٢٤ — ٢٠٢٦  ·  عمل حر  ·  يعمل على kahaai.ir  ·  v2.0.0',
                        'نظام استقبال ذكي متعدد المستأجرين لمراكز الاستشارات، يُطرح كأداة محادثة فارسية '
                        'كاملة الاتجاه تُدمج عبر وسم واحد. يشغّل مقابلة محادثية، وفحص GHQ-28، واستخراج '
                        'المفاهيم السريرية من النص الحر، ومحرك مطابقة مستشارين يعيد ضبط نفسه. دون نموذج '
                        'سحابي ولا تكلفة لكل رسالة ولا خروج بيانات الزائر من الخادم.'),
                       ('بوت مشورة ذكي — الاستقبال عبر Telegram',
                        '٢٠٢٤  ·  عمل حر  ·  v1.1.0',
                        'نفس ذكاء الاستقبال السريري، لكن كبوت على Telegram: محادثة موجّهة باثنتي عشرة '
                        'حالة، وفحص GHQ-28، ومحرك SpiralMatchEngine يعيد ضبط نفسه من تغذية راجعة اللوحة. '
                        'يدير المشرفون الإحصاءات واستيراد/تصدير Excel والبثّ وتدريب المحرك من داخل المحادثة. '
                        'دون API خارجي ولا نموذج سحابي.'),
                       ('ملف أعمال كمن — موقع Django ثلاثي اللغات ومولّد السيرة الذاتية',
                        '٢٠٢٤ — ٢٠٢٦  ·  مشروع شخصي  ·  يعمل على mhkaman.com  ·  v1.0.0',
                        'ملف الأعمال الذي تضمه هذه السيرة الذاتية: موقع Django ثلاثي اللغات (EN/FA/AR) '
                        'تُحرَّر كل صفحاته من لوحة الإدارة، مع مولّد سيرة ذاتية PDF ثلاثي اللغات يشكّل النص '
                        'من اليمين إلى اليسار عبر HarfBuzz، وتحليلات تحافظ على الخصوصية، وsitemap '
                        'وrobots.txt وllms.txt مدمجة.'),
                       ('مرسال كمن — محادثة مشفّرة فورية',
                        '٢٠٢٢ — ٢٠٢٣  ·  شخصي  ·  v7.0.1',
                        'مرسال مشفّر فوري مبني بالكامل من الصفر: مقابس TCP الخام، تشفير AES (Fernet)، مصادقة '
                        'bcrypt، تحديد المعدل وقاعدة بيانات SQLite — بواجهة CustomTkinter. يُنشر كملفَّذي '
                        'عميل وخادم.'),
                       ('موقع د. كمن — أرشيف وسائط متعددة (Django)',
                        '٢٠٢٣ — ٢٠٢٤  ·  مشروع عميل  ·  يعمل على drkaman.ir  ·  v1.1.0',
                        'منصة CMS مبنية على Django مع مصادقة آمنة وتخزين SQLite، وإدارة وسائط متعددة الصيغ '
                        '(تشغيل فيديو/صوت)، وتقديم محتوى ديناميكي مصنّف، منشورة مع nginx و gunicorn على خادم '
                        'Linux.'),
                       ('بوابة بلانيكا — منصة تعليمية (Django)',
                        '٢٠٢٣  ·  مشروع عميل  ·  v10.0.0',
                        'منصة تعليمية Django لتحليل الاختبارات والمسابقات: لوحات بصرية، ومدونة تعليمية، '
                        'ونظام مراجعات وتغذية راجعة، ودعم التقويم الهجري Solar، وحسابات django-allauth. '
                        'التخزين عبر SQLite.'),
                       ('متصفح كمن — متصفح سطح مكتب',
                        '٢٠٢٣  ·  شخصي  ·  v1.1.0',
                        'متصفح ويب لسطح المكتب مبني بـ C# على محرك Edge WebView2 (Chromium): تنقّل بتبويبات، '
                        'شريط عنوان مع بحث احتياطي، سجل رجوع وتقدّم، مفضّلة، وغلاف أصلي لويندوز حول محرك '
                        'متصفح حقيقي.'),
                       ('دردشة كمن الذكية — مساعد سطح مكتب (C#)',
                        '٢٠٢٣  ·  شخصي  ·  v1.1.0',
                        'مساعد دردشة سطح مكتب بـ C# و WinForms يشغّل نماذج DeepSeek عبر OpenModel API وينطق '
                        'الردّ بمحرك النطق المدمج في ويندوز. تُقرأ مفتاح API عند التشغيل من متغيّر بيئة أو '
                        'app.config أو ملف إعدادات المستخدم — ولا تُدمج في الشيفرة أبداً. ملف تنفيذي واحد '
                        'بلا تبعيات.'),
                       ('بوت مجموعة القرآن — بوت بلا خادم على Bale',
                        '٢٠٢٣  ·  شخصي  ·  v1.2.1',
                        'بوت بلا خادم لمجموعات قراءة جزء القرآن الأسبوعية على مراسلة Bale — Cloudflare '
                        'Workers و KV مع جدولة cron، وإسناد متناوب للأجزاء، وحديث أسبوعي. دون خادم ولا '
                        'فاتورة استضافة.')]),
                     ('المهارات التقنية',
                      [('لغات البرمجة', '', 'Python، C#، JavaScript، HTML، CSS'),
                       ('الأطر والمكتبات',
                        '',
                        'Django، FastAPI، Windows Forms، Edge WebView2، PyQt6، CustomTkinter، yt-dlp، '
                        'django-allauth، jdatetime'),
                       ('قواعد البيانات',
                        '',
                        'SQLite، SQL، Cloudflare KV، التقويم الهجري Solar عبر jdatetime'),
                       ('هندسة الذكاء الاصطناعي و LLM',
                        '',
                        'Gemini API، واجهات متوافقة مع OpenAI، DeepSeek، SSE Streaming، Tool Calling، فحص '
                        'GHQ-28، استخراج المفاهيم، معالجة PDF/EPUB'),
                       ('الأدوات والبنية التحتية',
                        '',
                        'Git، nginx، gunicorn، خوادم Linux، Cloudflare Workers/KV، REST APIs'),
                       ('الشبكات والأمان',
                        '',
                        'مقابس TCP، تشفير AES/Fernet، bcrypt، تحديد المعدل، إعدادات البروكسي، مفاهيم '
                        'Network+')]),
                     ('التعليم',
                      [('التعليم الثانوي',
                        'التخرج المتوقع: منتصف ٢٠٢٨',
                        'هياكل البيانات والخوارزميات  ·  أساسيات تعلم الآلة (freeCodeCamp)  ·  رياضيات '
                        'متقدمة ومنطق وإحصاء  ·  مفاهيم الشبكات (Network+)')]),
                     ('اللغات',
                      [('الفارسية', '', 'لغة أم'),
                       ('العربية', '', 'بطلاقة — تواصل وفهم قويان'),
                       ('الإنجليزية', '', 'فوق المتوسط (التوثيق التقني والتواصل المهني)')])]}}
