# -*- coding: utf-8 -*-
FAN = {
    "nom": "Operatsion tizimlar",
    "kod": "OPT12606",
    "yonalish": "60610300 – Kompyuter injiniringi: Multimedia texnologiyalari",
    "shakl": "kunduzgi",
    "kurs": "3-kurs", "semestr": "5-semestr", "kredit": 6,
    "soat": "180 soat: 30 soat ma’ruza, 42 soat tajriba, 108 soat mustaqil ta’lim",
    "manba": r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\3-kurs Kunduzgi\Operatsion tizimlar.pdf",
    "tuzuvchi": "M.B.Turg‘unov – Andijon davlat universiteti “Kompyuter injiniringi” kafedrasi katta o‘qituvchisi.",
    "maqsad": (
        "talabalarda operatsion tizimlarning mazmuni, predmeti va vazifalari, rivojlanish tamoyillari, "
        "arxitekturasi va ishlash mexanizmlari, shuningdek, kompyuter tizimlarining apparat va dasturiy "
        "resurslarini boshqarish texnologiyalari haqida chuqur bilim va amaliy ko‘nikmalarni shakllantirishdir. "
        "Operatsion tizimlarning asosiy funksiyalari, tarkibiy qismlari, tizim yadrosi, jarayonlar va oqimlarni "
        "boshqarish, protsessor vaqtini taqsimlash, xotirani boshqarish, fayl tizimlari hamda kiritish-chiqarish "
        "qurilmalarini boshqarish tamoyillarini o‘rganish fanning asosiy mazmunini tashkil etadi.\n"
        "Operatsion tizimlarning turlari va arxitekturalari, jarayonlarni rejalashtirish va sinxronlashtirish, "
        "o‘zaro bloklanish (deadlock) muammolarini aniqlash va oldini olish, virtual xotira va xotira "
        "iyerarxiyasini boshqarish, fayl tizimlarini tashkil etish, tizim chaqiriqlari, uzilishlar va "
        "kiritish-chiqarish mexanizmlaridan foydalanishning nazariy va amaliy asoslarini o‘rgatishdan iborat. "
        "Shu bilan birga, talabalarda Linux, Unix va Windows kabi zamonaviy operatsion tizimlarda ishlash, "
        "ularni sozlash va boshqarish, foydalanuvchi huquqlarini tashkil etish, jarayonlarni monitoring qilish, "
        "tizim resurslaridan samarali foydalanish hamda operatsion tizimlarda axborot xavfsizligini ta’minlash "
        "bo‘yicha kompetensiyalarni rivojlantirish ko‘zda tutiladi."
    ),
}
AMALIY_TUR = "laboratoriya"   # fan dasturida «Tajriba (T)»
MARUZA = [
    (2, "Kirish va operatsion tizimlar (OT) roli. “Operatsion tizim nima?” konseptsiyasi, tarix, funktsiyalar.",
     ["Operatsion tizim haqida tushuncha.",
      "Operatsion tizimlarning rivojlanish tarixi.",
      "Operatsion tizimlarning asosiy vazifalari [1,3,5]"]),
    (2, "Operatsion tizimlarning rivojlanish tarixi.",
     ["Operatsion tizimlarning paydo bo‘lishi.",
      "Operatsion tizimlarning rivojlanish bosqichlari.",
      "Zamonaviy operatsion tizimlarning rivojlanishi. [1,5]"]),
    (2, "Jarayonlar va oqimlar (processes & threads): holatlar, kontekst almashinuvi.",
     ["Jarayon va oqim haqida tushuncha.",
      "Jarayonlarning asosiy holatlari.",
      "Kontekst almashinuvi va uning ahamiyati. [1,3,5]"]),
    (2, "Operatsion tizimning tuzilishi va asosiy qismlari.",   # fan dasturida «M4-5», soati 2
     ["Operatsion tizimning tuzilishi.",
      "Operatsion tizimning asosiy qismlari.",
      "Operatsion tizim qismlarining vazifalari. [1,3,5]"]),
    (2, "Scheduler algoritmlari: FCFS, SJF, Round Robin, ko‘p darajali navbatlar.",
     ["Jarayonlarni rejalashtirish va scheduler tushunchasi.",
      "FCFS, SJF va Round Robin algoritmlari.",
      "Ko‘p darajali navbatlar va ularning afzalliklari. [3,5]"]),
    (2, "Deadlock: aniqlash, oldini olish, hal qilish.",
     ["Deadlock tushunchasi va uning yuzaga kelish sabablari.",
      "Deadlockni aniqlash va oldini olish usullari.",
      "Deadlockni hal qilish usullari. [1,2,5]"]),
    (2, "Xotira boshqaruvi: fizik va virtual xotira, segmentatsiya, paging.",
     ["Fizik va virtual xotira haqida tushuncha.",
      "Xotirani segmentatsiya qilish.",
      "Paging va uning ishlash prinsipi. [2,5]"]),
    (2, "Fayl va katalog tushunchalari.",
     ["Fayl haqida tushuncha va uning turlari.",
      "Katalog va uning tuzilishi.",
      "Fayl va kataloglar bilan ishlash. [3,5]"]),
    (2, "Fayl tizimlari va ularning turlari.",
     ["Fayl tizimi haqida tushuncha.",
      "Fayl tizimlarining asosiy turlari.",
      "Fayl tizimlarining vazifalari va farqlari. [1,3,5]"]),
    (2, "I/O tizimlari va qurilmalar: buffering, polling, interruptlar, device driverlar.",
     ["I/O tizimi va qurilmalar haqida tushuncha.",
      "Buferlash, polling va interruptlar.",
      "Qurilma drayverlari va ularning vazifalari. [1,3,5]"]),
    (2, "Qurilma drayverlari va ularning vazifalari.",
     ["Qurilma drayveri haqida tushuncha.",
      "Qurilma drayverlarining asosiy vazifalari.",
      "Qurilma drayverlarining operatsion tizim bilan ishlashi. [1,3,5]"]),
    (2, "Operatsion tizimlarda axborot xavfsizligi asoslari.",
     ["Operatsion tizimlarda axborot xavfsizligi haqida tushuncha.",
      "Axborotni himoyalash usullari.",
      "Operatsion tizimlarda xavfsizlikni ta’minlash vositalari. [1,3,5]"]),
    (2, "Virtualizatsiya, virtual mashinalar va konteynerlar haqida umumiy tasavvur.",
     ["Virtualizatsiya haqida tushuncha.",
      "Virtual mashinalar va ularning ishlash prinsipi.",
      "Konteynerlar va ularning afzalliklari. [1,5]"]),
    (2, "Zamonaviy operatsion tizimlar va ularning imkoniyatlari.",
     ["Zamonaviy operatsion tizimlar haqida tushuncha.",
      "Zamonaviy operatsion tizimlarning asosiy imkoniyatlari.",
      "Zamonaviy operatsion tizimlarning qo‘llanilish sohalari. [1,4,5]"]),
]
AMALIY = [
    (2, "Operatsion tizim bilan tanishish va uning interfeysi"),
    (2, "Operatsion tizimlar bilan tanishish va ularning turlari"),
    (2, "Windows operatsion tizimini o‘rnatish va dastlabki sozlash"),
    (2, "Linux (Ubuntu) operatsion tizimini virtual mashinaga o‘rnatish"),
    (2, "Buyruqlar satri (Cmd) bilan ishlash"),
    (2, "Asosiy buyruqlar: cd, dir, mkdir, copy, del"),
    (2, "Disklarni boshqarish va bo‘limlarga ajratish"),
    (2, "Disk bo‘limlari (partition) va fayl tizimlari bilan ishlash"),
    (2, "Tarmoq sozlamalarini ko‘rish va o‘zgartirish"),
    (2, "Tarmoq diagnostika buyruqlari bilan ishlash (ping, traceroute, netstat)"),
    (2, "Masofaviy ulanish xizmatlarini sozlash (SSH)"),
    (2, "Operatsion tizim xavfsizligi va foydalanuvchi huquqlari"),
    (2, "ext4, NTFS, FAT32 strukturasini tahlil qilish"),
    (2, "Vazifalar dispetcheri (Task Manager) bilan ishlash"),
    (2, "fork(), exec(), wait(), pipe() funksiyalarini amalda"),
    (2, "TCP/IP orqali socket dasturlash (client-server)"),
    (2, "MMU Paging va TLB’ni ishlashini modellashtirish"),
    (2, "Linux ACL, root/regular user rollari, sudo, chmod"),
    (2, "Docker bilan virtual muhit yaratish"),
    (2, "Android kernel, RTOS, yoki Xv6 tahlili"),
    (2, "Eski tizim migratsiya amaliyoti."),
]
MUSTAQIL = [
    (6, "Operatsion tizimga kirish"),
    (6, "Kompyuter tizimi arxitekturasi va OT o‘rni"),
    (6, "Jarayonlar (process) va oqimlar (threads)"),
    (6, "Jarayonlararo muloqot (IPC)"),
    (6, "CPU resurslarini boshqarish (Scheduling)"),
    (6, "Xotira boshqaruvi asoslari"),
    (6, "Virtual xotira"),
    (6, "Kirish–chiqish tizimi (I/O management)"),
    (6, "Fayl tizimlari"),
    (6, "Disk boshqaruvi"),
    (6, "Tizim chaqiriqlari (System calls)"),
    (6, "Xavfsizlik va ruxsatlar"),
    (6, "Virtualizatsiya asoslari"),
    (6, "Distribyutilangan OT’lar (kirish)"),
    (6, "Zamonaviy OT misollari"),
    (6, "Operatsion tizimlarda dasturlarni o‘rnatish va boshqarish"),
    (6, "Foydalanuvchi interfeysi turlari (CLI va GUI)"),
    (6, "OT o‘rnatish va yangilash jarayoni"),
]
TN = [
    "TN1: Talabalar operatsion tizimlarining asosiy tushunchalari, komponentlari va tamoyillari haqida mustahkam tushunchaga ega bo‘ladilar.",
    "TN2: Talabalarga Operatsion tizimlar arxitekturasi va komponentlarini tushuntirish",
    "TN3: Jarayon va iplar (processes and threads) tushunchasi hamda ularni boshqarish usullarini o‘rgatish, sinxronizatsiya mexanizmlarini (mutex, semaphore, monitor) amaliyotda qo‘llashni o‘rgatish",
    "TN4: Virtual xotira, paging, swapping kabi mexanizmlarni tushuntirish va kodlash asoslarini berish, disk boshqaruvi va fayl tizimi tuzilmasi (ext4, FAT32, NTFS) bilan tanishtirish",
    "TN6: Foydalanuvchi va tizim o‘rtasidagi interfeys — system calls, I/O, signal va interruptlar ishlashini haqida ko‘nikmasiga ega bo‘lishi kerak.",
    "TN7: Operatsion tizimning xavfsizlik, himoya, tarmoq boshqaruvi kabi zamonaviy komponentlari haqida ko‘nikmasiga ega bo‘lishi kerak.",
    "TN8: Real amaliy muhitda Linux, Unix, Windows Server, yoki mikroyadroli OSlarda tizim darajasi haqida ko‘nikmasiga ega bo‘lishi kerak.",
]
ADABIYOT = [
    # Asosiy adabiyotlar
    "1. Z.U.Ortiqov., X.M.Axmedov., X.U.Mamadaliyev. “Operatsion tizimlar 1-tom”. Darslik. A-2024",
    "2. Abraham Silberschatz, Peter Baer Galvin, Greg Gagne. Operating system concepts Ninth edition, 2018. – 944 p. ISBN: 9781118063330, ISBNBRV: 9781118129388.",
    "3. Andrew S. Tanenbaum, Modern Operating Systems",
    "4. Э.Таненбаум, Х.Бос. Современные операционные системы 4-е издание — СПб.: Питер, 2015. — 1120 с.: ил. — (Серия Классика computer science»).",
    "5. Arpaci-Dusseau R. H., Arpaci-Dusseau A. C. Operating Systems: Three Easy Pieces. 2023 https://pages.cs.wisc.edu/~remzi/OSTEP/?utm_source (TOP 300)",
    "6. Silberschatz A., Galvin P. B., Gagne G. Operating System Concepts. 10th Edition. John Wiley & Sons, 2018. — https://codex.cs.yale.edu/avi/os-book/OS10/?utm_source (TOP 300)",
    "7. CS 350 – Operating Systems. University of Waterloo. — https://student.cs.uwaterloo.ca/~cs350/W23/reading.shtml?utm_source (TOP 300)",
    # Qo‘shimcha adabiyotlar
    "8. Windows 2000 настройка и оптимизация производительности М: ЭКОМ 2022. Ахметов К. Руководства по Microsoft Windows: Бином2003",
    "9. А.В.Гордеев«Операционные системы» Учебник, Изд. Питер, 2016г.",
    "10. В.Т.Олифф, Н.А.Олифер,«Компьютерные сети»,Учебник,Изд.Питер,2020 г.",
    "11. Birbasov M.R. Operatsion tizimlar, muhitlar va qobiqlar: darslik. - Stavropol, 2019. - 120 b.",
    "12. Джекобсон Дж. MS Office 2000 Основнме приложения. Русская редакция 2017.",
    # Axborot manbaalari
    "13. www.library.tuit.uz",
    "14. www.ziyonet.uz",
]
MOSLIK = [
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\3-kurs Kunduzgi\Operatsion tizimlar (2).pdf",
     "60610400 – Dasturiy injiniring, kunduzgi, 3-kurs 5-semestr, kod OPT1506; 14 M (30 soat) / 21 T (42 soat) / 18 MT (108 soat); "
     "tuzuvchi I.D.Xabibullayeva. Maqsad, TN, ma’ruza va tajriba mavzulari, mustaqil ta’lim va adabiyotlar asosiysi bilan aynan bir xil; "
     "faqat muqova/yo‘nalish, kod va tuzuvchi farq qiladi."),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\3- kurs masofaviy\Operatsion tizimlar.pdf",
     "60610100 – Axborot tizimlari va texnologiyalari, masofaviy, 3-kurs 6-semestr, kod OPT2606, Tanlov; 14 M (30) / 21 T (42) / 18 MT (108). "
     "Ma’ruza sarlavhalari va tajriba/mustaqil ta’lim ro‘yxati bir xil, lekin ma’ruza kichik mavzulari, maqsad va TN matnlari "
     "boshqacha (axborot tizimlariga moslangan)."),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\3- kurs masofaviy\Operatsion tizimlar (2).pdf",
     "60610400 – Dasturiy injiniring, masofaviy («ishchi dasturi»), 3-kurs 5-semestr, kod OPT1506; 14 M (30) / 21 T (42) / MT (108); "
     "mazmuni kunduzgi «(2)» varianti bilan bir xil ko‘rinadi (7 sahifa)."),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\4-kurs Sirtqi\Operatsion tizimlar (3).pdf",
     "60610500 – Kompyuter injiniringi (AT-servis), sirtqi, 4-kurs 7-semestr, kod OSYS16MBK; 180 soat: 5 M (10 soat) / 6 T (12 soat) / 158 MT. "
     "Ma’ruzalar birlashtirilgan (masalan, «Operatsion tizimlarning tushunchasi, vazifalari va rivojlanish tarixi»), "
     "tajribalar umumlashtirilgan; maqsad va TN masofaviy 60610100 varianti kabi."),
]
IZOH = (
    "Asos: 3-kurs Kunduzgi\\Operatsion tizimlar.pdf (60610300, M.B.Turg‘unov) – ikkala kunduzgi variant mazmunan bir xil, "
    "bu fayl skaner orqali olingan va o‘qilishi aniqroq; matn «(2)» varianti bilan solishtirib tekshirildi. "
    "O‘qilmagan joy yo‘q. "
    "Nomuvofiqliklar: (1) jadvalda ma’ruza 30 soat deyilgan, lekin 14 ta qator (M1, M2, M3, M4-5, M6–M15) har biri 2 soatdan = 28 soat; "
    "«M4-5» bitta qator, soati 2 deb yozilgan. (2) Ta’lim natijalarida TN5 yo‘q (TN4 dan keyin TN6). "
    "(3) Muqovada «FANINING O’QUV DATURI» (DASTURI o‘rniga). (4) 12-adabiyotda «Основнме» (asl xato saqlandi). "
    "(5) 9-bo‘limdagi baholash mezonlari bulutli texnologiyalar haqida (boshqa fandan ko‘chirilgan ko‘rinadi) – kurs.py ga kiritilmagan. "
    "(6) Ma’ruza kichik mavzularining oxiridagi [1,3,5] kabi adabiyot havolalari asl matndagidek saqlandi. "
    "Mashg‘ulot turi fan dasturida «Tajriba (T)» – AMALIY_TUR = \"laboratoriya\"."
)
