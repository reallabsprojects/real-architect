# Release checklist · RealArchitect

## Current main and release scope - 2026-12-27

v0.3.4-rc.2 source prerelease. Main documentation/CI commit [ea0d5c5fc06d3f35a6019efd40587b892d3f1868](https://github.com/reallabsprojects/real-architect/commit/ea0d5c5fc06d3f35a6019efd40587b892d3f1868); not a new release. 31 offline Linux tests passed locally on this exact commit. GitHub Validate run 52123126123 completed successfully for Python 3.10 and 3.12. [Validate](https://github.com/reallabsprojects/real-architect/actions/runs/52123126123).

[95-control Real Labs release evidence register](docs/RELEASE_STANDARD_V2.md) and [support/recovery](docs/SUPPORT.md). Historical checklist below is preserved; references labelled current in older dated records refer to those historical snapshots. Keep unfinished P0 gates open.

# چک‌لیست انتشار

## v0.3.4-rc.2 candidate — 2026-12-24
- RC1 public CI failed on Python 3.10 because a contrast test required exact floating-point equality; 3.12 passed. Fix only test comparison precision, retain exact metadata and threshold validation. No runtime change.
- [x] RC2 repository tests: 31/31 on CPython 3.10.22, 31/31 on 3.12.16.
- [x] RC2 extracted source tests: 31/31 on CPython 3.10.22 and 3.12.16.
- [ ] Verify new immutable tag, native packages and checksum, CI, public website and downloads after release. Host activation remains unverified.
- [x] Preserve RC1 and prior releases, MIT code/docs scope, exclude protected media, brand artwork and font files from new native packages.

## v0.3.4-rc.1 candidate — 2026-12-24
- Scope: documentation, second fictional seed journal demo, 2 offline regression tests; CLI unchanged. MIT code/doc terms unchanged, trademarks excluded. No new external artwork or fonts.
- Source archive: code, text docs, existing test fixtures and generated HTML only; excludes brand artwork, images, legacy release binaries and font files.
- Required release verification: native release assets and SHA-256, main/tag identity, CI, host activation still separately gated. Historical v0.3.3 audit below remains pinned.
- پیش‌انتشار آموزشی؛ آزمون روی میزبان واقعی و تأیید کامل دسترس‌پذیری انجام نشده‌اند.

[Real Labs master checklist](https://github.com/reallabsprojects/reallabsprojects/blob/main/RELEASE_CHECKLIST.md) · [Current public release](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.3) · [Website](https://reallabsprojects.github.io/real-architect/)

**Audit date / تاریخ بررسی:** 2026-12-22. **Tag:** `v0.3.3`. **Main evidence snapshot:** [`95497c9`](https://github.com/reallabsprojects/real-architect/tree/95497c96b1197a1d72ed2a0763145b3b225c1b69).

**Scope / دامنه:** Public MIT agent skill; v0.3.3 preview, not production accessibility certification. / اسکیل متن‌باز؛ پیش‌نسخه، نه گواهی دسترس‌پذیری.

`[x]` = documented evidence at the pinned snapshot (not a blanket certification). `[ ]` = pending or not verified for the stated build; do not tick without evidence. / تایید فقط برای شواهد مشخص این نسخه؛ موارد باز باید مستند و آزموده شوند.

## Current-release record / وضعیت نسخهٔ فعلی

- [x] Release stage and exact public scope / نوع انتشار و محدوده: Public MIT agent skill; v0.3.3 preview, not production accessibility certification. / اسکیل متن‌باز؛ پیش‌نسخه، نه گواهی دسترس‌پذیری.
- [x] Tag and public download identity / تطبیق تگ و فایل: `v0.3.3`; public release API identifies it as a prerelease. README identifies the current release; website and release page returned HTTP 200 on this audit. Review all labels again for each new build.
- [x] Recorded QA and limits / گزارش آزمون و محدودیت: 29/29 Linux; 28 Windows passed, 1 symlink skip; 6 CLI checks; isolated Windows standalone init, doctor and FA RTL smoke. / آزمون‌های ثبت‌شده؛ میزبان واقعی، مرورگر و دسترس‌پذیری تولید تأیید نشده.
- [ ] Clean installation/upgrade/rollback or supported portable/host startup / نصب و ارتقا و بازگردانی کامل: only the checks documented above are evidenced; complete outstanding product-specific gates below.
- [x] RC2 direct source and skill release archives and SHA-256 manifest / پیوست‌های واقعی RC2: verified independent download and checksums on 27 Dec 2026: [release](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.4-rc.2). Source SHA-256 `697ce673faa050590c32e7970f1323b38ff5b03437770a84f68fc4d8ddd3897e`; skill SHA-256 `b89622333ba0e3e01b4c66c19a91b01288c89f557c3e931d664d3de472a49948`. These are archives, not signed desktop binaries; checksum is not a publisher signature. Future releases require fresh independent verification.
- [x] Visual evidence is scoped / تصویر و دمو: Example Fieldnote and brand cover are identified examples, not current live host screenshots. / نمونهٔ طراحی، نه محیط واقعی میزبان.
- [x] License and third-party rights are documented / حقوق و مجوز: [MIT](LICENSE), [credits](CREDITS.md); existing terms and trademark restrictions unchanged; no third-party fonts bundled.
- [x] Existing project guides and support / راهنما، مستندات و گزارش مشکل: [QA](docs/QA.md), [install](docs/INSTALL.md), [changelog](CHANGELOG.md), [credits](CREDITS.md). Issue templates exist. Creator: Amir Mirbagheri · Real Labs.
- [ ] Scan source/artifact secrets for the next release and record SHA-256/SBOM/provenance for new artifact / بررسی مجدد اسرار و فایل‌ها؛ no new build is produced by this documentation change.
- [ ] Final public verification before announcing a new release / بررسی پروفایل، صفحهٔ ریلیز، سایت، دانلود برای نسخهٔ بعدی.

## Versioned downloads / دانلود و صحت فایل

Immutable raw download links in release notes; native release assets absent / لینک ثابت در توضیحات؛ پیوست مستقیم هنوز ندارد

- [Skill ZIP](https://raw.githubusercontent.com/reallabsprojects/real-architect/2b2385b496071208fee096536c7e62fae11c79d9/RealArchitect-0.3.3-Skill.zip) — HTTP 200 on audit
- [Source ZIP](https://raw.githubusercontent.com/reallabsprojects/real-architect/2b2385b496071208fee096536c7e62fae11c79d9/RealArchitect-0.3.3-Source.zip) — HTTP 200 on audit
- [SHA-256 manifest](https://raw.githubusercontent.com/reallabsprojects/real-architect/2b2385b496071208fee096536c7e62fae11c79d9/RealArchitect-0.3.3-SHA256SUMS.txt) — HTTP 200 on audit

## Product-specific release gates / آزمون‌های لازم قبل از نسخهٔ بعدی

- [ ] Native host install/activation with approval and rollback on supported hosts; verify no overwrite of existing skills. / فعال‌سازی واقعی و بازگردانی.
- [ ] Verify emitted contrast, RTL, SVG, template output and symlink rejection on Windows and Linux; keep production accessibility claims limited. / آزمون خروجی، RTL و پیوند نمادین.
- [ ] Attach exact already-verified ZIPs and manifest as normal release assets if available; keep immutable fallback links and historical tags. / تکمیل پیوست‌های ریلیز بدون تغییر فایل‌های قدیمی.

## Required for every next release / الزامات هر انتشار بعدی

- [ ] Record exact tag, commit, version, supported platforms, release type, build commands, artifact names, platform/architecture, and rollback path. / ثبت نسخه، محیط و مسیر بازگردانی.
- [ ] Run automated tests and user-visible smoke; record pass/fail/skip and unsupported paths; distinguish live device/network from simulation. / ثبت نتایج واقعی.
- [ ] Verify checksums against exact downloadable bytes, verify publisher signatures if claimed, and ensure download links work. / هش و امضای واقعی.
- [ ] Update FA/EN README, About, changelog, versioned release notes, site, actual current-build image/demo and known limitations. / هماهنگی تمام مستندات و رسانه‌ها.
- [ ] Check third-party licenses, artwork/fonts, privacy/security documentation and source/asset secret scans; do not publish private data or broaden licensing. / بررسی حقوق، حریم خصوصی و امنیت.
- [ ] Confirm backup/restore where user data is held, accessibility and performance; preserve existing release tags and assets. / حفظ داده و نسخه‌های قبلی.
- [ ] Verify public links and actual release state after publishing, then announce to approved channels; track genuine feedback, issues and traffic. / بررسی پس از انتشار و بازخورد واقعی.

**Release sign-off / تأیید نهایی:** pending for the next release. A documentation audit is not a new binary release, stability claim or security certification.
