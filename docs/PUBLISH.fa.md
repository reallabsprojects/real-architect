# انتشار قدم‌به‌قدم RealArchitect در GitHub

> **راهنمای تاریخی Beta 1:** تگ و فرمان‌های زیر مراحل انتشار اولیه را ثبت می‌کنند، نه انتشار بعدی. برای انتشار فعلی از [ساختار مخزن](REPOSITORY_LAYOUT.md)، [چک‌لیست انتشار](https://github.com/reallabsprojects/reallabsprojects/blob/main/RELEASE_CHECKLIST.md) و [ریلیزهای نسخه‌بندی‌شده](https://github.com/reallabsprojects/real-architect/releases) استفاده کنید. تگ موجود را دوباره نسازید.

[English](PUBLISH.md) · [صفحه اصلی](../README.fa.md)

این بسته برای اولین انتشار عمومی نسخه آزمایشی `v0.1.0-beta.1` آماده شده است. هیچ مخزنی ایجاد نشده است. ابتدا نام طراح و حقوق برند را تأیید کنید.

## روش پیشنهادی: GitHub Desktop (ویندوز/مک)

1. ZIP مخزن را استخراج کنید. پوشه‌ای را انتخاب کنید که `README.md`، `skills/` و `.github/` در ریشه آن هستند؛ خود ZIP را به‌عنوان سورس آپلود نکنید.
2. [GitHub Desktop](https://desktop.github.com/) را نصب و با حساب اصلی مجموعه وارد شوید. حساب یا سازمان مقصد را بررسی کنید.
3. File → Add local repository را انتخاب کنید؛ اگر پوشه هنوز مخزن Git نیست، از گزینه ساخت مخزن در همان پوشه استفاده کنید. مطمئن شوید فایل‌ها در ریشه مخزن قرار دارند و هیچ پوشه تودرتوی اضافه‌ای ایجاد نشده است.
4. همه فایل‌ها را در Changes بررسی کنید. فایل‌های محرمانه نباید وجود داشته باشند. Commit message: `feat: initial RealArchitect public beta`، سپس Commit to main.
5. Publish repository را انتخاب کنید. Name: `real-architect`، Description: `Open-source Agent Skill for product and brand architecture by Real Labs.` سازمان یا حساب درست را انتخاب کنید. برای انتشار عمومی تیک Keep this code private را بردارید. اگر مالک یا نام درست نیست، متوقف شوید.
6. روی Publish Repository بزنید. View on GitHub را باز کنید و README، پوشه‌های skills/docs و نام طراح را بررسی کنید. اگر مخزن از قبل وجود دارد، این مسیر را تکرار نکنید؛ ابتدا مخزن موجود را clone و تغییرات را در شاخه جدا بررسی کنید.
7. در Actions بررسی کنید گردش‌کار validate موفق است. اگر خطا داشت، قبل از انتشار نسخه عمومی اصلاح کنید.
8. در About مخزن، توضیحات و topics زیر را اضافه کنید: `agent-skills`, `product-design`, `design-tokens`, `branding`, `ux`, `rtl`. تصویر `brand/cover.png` را در Settings → General → Social preview در صورت دسترسی بارگذاری کنید.
9. در صفحه مخزن، Releases → Draft a new release. تگ جدید `v0.1.0-beta.1` را روی main بسازید، عنوان `RealArchitect Beta 1` و متن `docs/RELEASE-NOTES.md` را وارد کنید. فایل `dist/real-architect-skill.zip` را پیوست کنید؛ تیک pre-release را بزنید. ابتدا draft را بررسی کنید.
10. Publish release؛ لینک واقعی را در مرورگر ناشناس باز کنید، فایل را دریافت و باز کنید، سپس تبلیغات را با لینک واقعی منتشر کنید.

## روش خط فرمان

از ریشه پوشه استخراج‌شده، پس از نصب [Git](https://git-scm.com/) و [GitHub CLI](https://cli.github.com/):

```bash
python -m unittest discover -s tests -v
python tools/package_skill.py
gh auth login
gh auth status
git init -b main
git add .
git commit -m "feat: initial RealArchitect public beta"
```

در دستورهای زیر `YOUR_OWNER` را با نام واقعی حساب یا سازمان اصلی جایگزین کنید. اگر مخزن موجود است، دستور ساخت را اجرا نکنید.

```bash
gh repo create YOUR_OWNER/real-architect --public --source=. --remote=origin --push
gh run list --repo YOUR_OWNER/real-architect
```

بعد از بررسی موفق Actions و صفحه عمومی:

```bash
gh release create v0.1.0-beta.1 dist/real-architect-skill.zip --repo YOUR_OWNER/real-architect --target main --prerelease --title "RealArchitect Beta 1" --notes-file docs/RELEASE-NOTES.md
gh release view v0.1.0-beta.1 --repo YOUR_OWNER/real-architect
```

توکن یا رمز را در چت وارد نکنید. اگر از اتصال GitHub در ChatGPT استفاده می‌کنید، فقط مالک اصلی و مخزن مورد نظر را مجاز کنید؛ قابلیت ایجاد مخزن و انتشار release به مجوز و ابزار اتصال بستگی دارد.

## منابع رسمی
- [GitHub Desktop](https://docs.github.com/en/desktop/overview/creating-your-first-repository-using-github-desktop)
- [انتقال سورس](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)
- [مدیریت Release](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)
