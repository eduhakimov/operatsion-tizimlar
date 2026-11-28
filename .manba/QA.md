# QA jurnali — operatsion-tizimlar

**Sana:** 2026-11-28. **Kim:** Claude (QA sessiyasi), subagentlar yordamida.

## Usul
- Har bir dars (o‘zbekcha) headless Chrome’da ochildi: konsol xatolari, barcha vidjet/test yechim bilan sinaldi (`sinov_brauzer.py`) — **0 xato**.
- 375px va 1366px kenglikda gorizontal toshish, singan rasm, profil sayt havolasi tekshirildi.
- Statik tekshiruv: reja.py bandlari ↔ h2 (hammasi mos), emoji, tashqi havolalar (`target=_blank`), rasmlar, Mustaqil ish.
- Mazmun: subagentlar har darsni faktik/test/imlo/syllabus bo‘yicha o‘qib chiqdi; har bir topilma manbada tekshirilib, keyin tuzatildi.
- Python yechimlari `tekshir.py` bilan qayta sinaldi.

## Umumiy tuzatishlar
- `tema.css`: tor ekran uchun «QA-mobil» bloki (select/pre/svg/code, vidjet jadvallari, tab qatorlari, grid min-width).
- Dvigatel CSS (pager, checklist, topbar, code) — dvigatel egasi tuzatdi.

## Manbadagi tuzatishlar (darslar/*.html)
- **m02**: «"Deyarli 2 baravar qisqaradi"» → «"Taxminan 1,6 baravar qisqaradi"»
- **m02**: «Linux dunyodagi eng kuchli superkompyuterlarning barchasida ishlaydi.» → «2026-yil holatiga ko‘ra Linux TOP500 ro‘yxatidagi eng kuchli superkompyuterlarning barchasida ishlaydi.»
- **m02**: «Bugungi Windows 10/11 — NT avlodi» → «Bugungi Windows 11 (va qo‘llab-quvvatlashi 2025-yil oktabrida tugagan Windows 10) — NT avlodi»
- **m04**: «(5 va 14-ishlar)» → «(4- va 5-ishlar)»
- **m04**: «Operatsion tizim qismlarining vazifalari » → «Operatsion tizim qismlarining vazifalari   QisqachaJarayonlar boshqaruvchisi protsessor vaqtini taqsimlaydi va jarayonla»
- **m05**: «konvoy effektiga eng ko‘p uchraydi?» → «konvoy effektiga eng ko‘p duchor bo‘ladi?»
- **m06**: «P1 ning ehtiyoji eng kichik.» → «Ro‘yxat boshidan qaralganda Need ≤ Work shartini birinchi bo‘lib P1 qanoatlantiradi (P3 ham sig‘adi, lekin u ro‘yxatda k»
- **m06**: «Bank to‘lov tizimlari (Payme, Click kabi)» → «Bank to‘lov tizimlari (odatiy yondashuv)»
- **m09**: «Montirovka: fayl tizimi» → «Ulash (mount): fayl tizimi»
- **m09**: «montirovka qilish (mount — ulash)» → «ulash (mount, «montirovka»)»
- **m09**: «(montirovka qilinmagan holda!)» → «(ulanmagan holda!)»
- **m09**: «Montirovka qilingan bo‘limda» → «Ulangan bo‘limda»
- **m09**: «o‘yin pristavkasi» → «o‘yin konsoli»
- **m11**: «bitta xavfsizlik dasturi drayverining nosoz yangilanishi» → «bitta xavfsizlik dasturining (CrowdStrike Falcon) nosoz kontent yangilanishi uning yadro rejimidagi drayverini qulatib,»
- **m12**: «Payme/ClickIlovaga kirishda PIN yoki barmoq izi, to‘lovda SMS kod» → «To‘lov ilovalariKo‘pgina to‘lov ilovalarida kirish PIN yoki barmoq izi bilan, to‘lov SMS kod bilan tasdiqlanadi»
- **m14**: «2017-yil noyabridan buyon dunyodagi» → «2017-yil noyabridan boshlab (2026-yil holatiga ko‘ra ham) dunyodagi»
- **m14**: «"e":"2017-yil noyabridan buyon shunday."» → «"e":"2017-yil noyabridan beri (2026-yil holatiga ko‘ra) shunday."»
- **m14**: «dunyodagi eng ko‘p tarqalgan OT — Android» → «eng ko‘p tarqalgan mobil OT — Android»
- **a01**: «Windows Explorer ni tanlab End task bosing.» → «Windows Explorer ni tanlab End task (Windows 11 da tugma «Restart» deb yozilgan bo‘lishi mumkin) bosing.»
- **a04**: «"q":"Laboratoriyada VM uchun eng xavfsiz tarmoq rejimi?","o":["NAT","Bridged Adapter","Hos» → «"q":"Internetga chiqishi kerak bo‘lgan laboratoriya VM si uchun eng xavfsiz tarmoq rejimi?","o":["NAT","Bridged Adapter"»
- **a04**: «"Debian 12 — barqaror server distributivi"» → «"Debian 13 — barqaror server distributivi (2026-yil holatiga ko‘ra)"»
- **a05**: «Namunaviy topshiriqlarni (5.2–5.6) o‘qing» → «Namunaviy topshiriqlarni (1–5) o‘qing»
- **a08**: «juda katta (TB lab)» → «juda katta (terabaytlar)»
- **a13**: «0x41C00000 = 1 101 004 800 bayt ≈ 1,03 GiB; 1024 baytlik yozuvlarda bu ~1 075 200 ta MFT» → «0x41C00000 = 1 103 101 952 bayt ≈ 1,03 GiB; 1024 baytlik yozuvlarda bu ~1 077 248 ta MFT»
- **a13**: «16 test.txt:maxfiy:$DATA» → «15 test.txt:maxfiy:$DATA»
- **a14**: «avtoyuklash — beshala dalilni tekshiring.» → «avtoyuklash — shu beshta dalilni ham tekshiring.»
- **a15**: «bir zumda uchta tizim chaqiruvi «raqsi»ni» → «bir zumda to‘rtta tizim chaqiruvi «raqsi»ni»

## Ataylab o‘zgartirilmaganlar
- Tayanch iboralardagi ruscha/inglizcha muqobillar (masalan «Rus tilida: …») — MUALLIF_QOLLANMA qoidasi bo‘yicha (atama muqobili qavsda) ataylab.
- O‘zbekcha birliklar (Gs, MGs, GGs) — o‘zbek ilmiy yozuvida to‘g‘ri.
- Kod ichidagi izoh/print matnlaridagi ASCII apostroflar — testlar buzilmasligi uchun tegilmadi.
- `data-sub="Lugʻat"` (U+02BB) — dvigatel/shablon darajasida, dvigatel egasiga yuborildi.
