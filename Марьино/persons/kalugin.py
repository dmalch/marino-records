# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

person("ekaterina_timofeevna_kalugina",
       mention("r1:Эммануиловка/627-255-452/1897/marriage/7/bride", "ekaterina_timofeevna_kalugina"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/m28/mother", "ekaterina_timofeevna_kalugina"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/m49/mother", "ekaterina_timofeevna_kalugina"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/m1/mother", "ekaterina_timofeevna_kalugina"),
       mention("r1:Эммануиловка/627-255-530/1903/birth/f20/mother", "ekaterina_timofeevna_kalugina"),
       mention("r1:Эммануиловка/627-279-17/1909/birth/m24/godmother", "ekaterina_timofeevna_kalugina"))

person("zahar_nazarovich_nazarov",
       mention("r1:Эммануиловка/627-255-452/1897/marriage/7/groom", "zahar_nazarovich_nazarov"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/m28/father", "zahar_nazarovich_kalugin"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/m49/father", "zahar_nazarovich_kalugin"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/m1/father", "zahar_nazarovich_kalugin"),
       mention("r1:Эммануиловка/627-255-530/1903/birth/f20/father", "zahar_nazarovich_kalugin"),
       name=Name(aliases=["Назаров"]))

# ai: Восприемник у шестерых детей Ивана Михайловича Свищёва и Ирины Николаевны (1880, 1883, 1884,
# ai: 1887, 1888, 1898). Восприемник 1874 года (мужская № 18) — он же: ему было 14 лет (родился
# ai: 13.01.1860), а другого Павла Петровича Калугина в книгах нет.
person("pavel_petrovich_kalugin",
       mention("r1:Эммануиловка/627-255-213/1874/birth/m18/godfather", "pavel_petrovich_kalugin"),
       mention("r1:Эммануиловка/627-255-260/1880/birth/m5/godfather", "pavel_petrovich_kalugin"),
       mention("r1:Эммануиловка/627-255-350/1888/birth/f15/godfather", "pavel_petrovich_kalugin"),
       mention("r1:Эммануиловка/627-255-461/1898/birth/m9/godfather", "pavel_petrovich_kalugin"))

# ai: Невеста Василия Петровича Калугина (брак 1876 № 6), Кузнецова из Жданной. Восприемница у троих
# ai: детей Ивана Дмитриевича Мыльникова (1882–1896), в 1884 году записана солдаткой.
person("varvara_jakovlevna_kalugina",
       mention("r1:Эммануиловка/627-255-227/1876/marriage/6/bride", "varvara_jakovlevna_kuznetsova"),
       mention("r1:Эммануиловка/627-255-282/1882/birth/f16/godmother", "varvara_jakovlevna_kalugina"),
       mention("r1:Эммануиловка/627-255-305/1884/birth/m18/godmother", "varvara_jakovlevna_kalugina"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/m26/godmother", "varvara_jakovlevna_kalugina"))

# ai: Гликерия, она же Лукерья: жена Мирона Парфентьева во дворе Дмитрия Максимовича Калугина
# ai: (сказка 1858 года, двор 12, 25 лет). Восприемница у Ивана Ивановича и Татьяны Макаровны
# ai: Мыльниковых в 1862–1865 годах.
person("glikerija_dmitrievna_kalugina",
       mention("r1:Марьино/12-1-2117/1858/household/12/member5", "glikerija_dmitrievna"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f26/mother", "glikerija_dmitrievna_kalugina"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f1/godmother", "glikerija_dmitrievna"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f22/mother", "glikerija_dmitrievna_kalugina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m11/godmother", "glikerija_dmitrievna_kalugina"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f_1/godmother", "glikerija_dmitrievna_kalugina"))

# ai: В сказке 1858 года (двор 12) — Дмитрий Максимов и жена Пелагея Тимофеева, обоим по 60½ лет.
# ai: Она погребена 28.05.1862 в 62 года, при муже.
person("dmitrij_maksimovich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/12/member1", "dmitrij_maksimovich_kalugin"),
       mention("r1:Эммануиловка/627-255-169/1862/death/f5/relative1", "dmitrij_maksimovich_kalugin"))

person("pelageja_timofeevna_kalugina",
       mention("r1:Марьино/12-1-2117/1858/household/12/member4", "pelageja_timofeevna_kalugina"),
       mention("r1:Эммануиловка/627-255-169/1862/death/f5/deceased", "pelageja_timofeevna_kalugina"))

# ai: В сказке 1858 года (двор 20) — Павел Иванов (25½ лет) и жена Матрёна Евдокимова (22); они же
# ai: родители Григория (рождение 1860, мужская № 7).
person("pavel_ivanovich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/20/member2", "pavel_ivanovich_kalugin"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m7/father", "pavel_ivanovich_kalugin"),
       mention("r1:Эммануиловка/627-255-171/1863/death/f5/relative1", "pavel_ivanovich_kalugin"))

# ai: Восприемница у Галушкиных в 1875 году (женская № 1): другой Матрёны Евдокимовны Калугиной в
# ai: книгах нет.
person("matrona_evdokimovna_kalugina",
       mention("r1:Марьино/12-1-2117/1858/household/20/member3", "matrona_evdokimovna_kalugina"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m7/mother", "matrona_evdokimovna_kalugina"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f1/godmother", "matrona_evdokimovna_kalugina"))

# ai: В сказке 1858 года (двор 1) — Пётр Егоров (22½ лет) и жена Ульяна Кириллова (19½); они же
# ai: родители Павла (рождение 1860, без номера) и Марии (1872, женская № 10). Поручитель 1870 (№ 6,
# ai: у двоюродного брата Василия Борисовича) и 1871 (№ 6) годов: другого Петра Егоровича Калугина в
# ai: книгах нет.
person("petr_egorovich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/1/member2", "petr_egorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m_1/father", "petr_egorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-190/1870/marriage/6/witness2", "petr_egorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-195/1871/marriage/6/witness1", "petr_egorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f10/father", "petr_egorovich_kalugin"))

# ai: «Ульяна Кирилова», жена Петра Егоровича, мать Марии (рождение 1872, женская № 10).
# ai: Восприемница 1874 года у Свищёвых; отчество там читается неуверенно.
person("juliana_kirillovna_kalugina",
       mention("r1:Марьино/12-1-2117/1858/household/1/member10", "juliana_kirillovna_kalugina"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m_1/mother", "juliana_kirillovna_kalugina"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f6ж/godmother", "juliana_kirillovna_kalugina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m3/godmother", "juliana_kirillovna_kalugina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m30/godmother", "juliana_kirillovna_kalugina"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f10/mother", "juliana_kirillovna_kalugina"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m16/godmother", "juliana_kirillovna_kalugina"))

# ai: Зять Дмитрия Максимовича Калугина, живший в его дворе (сказка 1858 года, двор 12, 28 лет).
# ai: «Миронъ Калугинъ», отец Варвары (рождение 1860, женская № 26), — он же: та же жена, Гликерия
# ai: Дмитриевна.
person("miron_parfenievich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/12/member2", "miron_parfenevich"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f26/father", "miron_kalugin"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f22/father", "miron_parfenevich_kalugin"))

# ai: Хозяин двора 1 в сказке 1858 года (56½ лет), поручитель 1861 года (№ 4 и 8), погребён
# ai: 16.03.1875 (мужская № 6) в 73 года. Не путать с младшим тёзкой: `egor_fedorovich_kalugin_2`.
person("egor_fedorovich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/1/member1", "egor_fedorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/4/witness1", "egor_fedorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/8/witness1", "egor_fedorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/2/witness2", "egor_fedorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/11/witness4", "egor_fedorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-219/1875/death/m6/deceased", "egor_fedorovich_kalugin"))

# ai: Дочь Павла Ивановича: в сказке 1858 года (двор 20) ей 3 года, погребена 7.03.1863 в 6 лет.
person("praskovja_pavlovna_kalugina",
       mention("r1:Марьино/12-1-2117/1858/household/20/member5", "praskovja_pavlovna_kalugina"),
       mention("r1:Эммануиловка/627-255-171/1863/death/f5/deceased", "praskovja_pavlovna"))

# ai: Приёмыш Егора Фёдоровича Калугина (сказка 1858 года, двор 1, 37½ лет); поручитель 1863 (№ 1),
# ai: 1865 (№ 5) и 1872 (№ 6 и 8) годов.
person("jakov_jakovlevich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/1/member4", "jakov_jakovlevich_kalugin"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/1/witness2", "jakov_jakovlevich_kalugin"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/5/witness4", "jakov_jakovlevich_kalugin"),
       mention("r1:Эммануиловка/627-255-173/1865/marriage/5/witness2", "jakov_jakovlevich_kalugin"),
       mention("r1:Эммануиловка/627-255-201/1872/marriage/6/witness3", "jakov_jakovlevich_kalugin"),
       mention("r1:Эммануиловка/627-255-201/1872/marriage/8/witness4", "jakov_jakovlevich_kalugin"))

# ai: Жена Якова Яковлевича (сказка 1858 года, двор 1, 36½ лет), восприемница 1863 года (женская №
# ai: 22).
person("anna_egorovna_kalugina",
       mention("r1:Марьино/12-1-2117/1858/household/1/member11", "anna_egorovna_kalugina"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f22/godmother", "anna_egorovna_kalugina"))

# ai: Жена Григория Борисовича (сказка 1858 года, двор 1, 18½ лет), восприемница 1863 (мужская № 25)
# ai: и 1865 (женская № 2) годов.
person("mavra_markovna_kalugina",
       mention("r1:Марьино/12-1-2117/1858/household/1/member13", "mavra_markovna"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m25/godmother", "mavra_markovna_kalugina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m15/godmother", "mavra_markovna_kalugina"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f2/godmother", "mavra_markovna_kalugina"))

# ai: Племянник Егора Фёдоровича Калугина (сказка 1858 года, двор 1, 12 лет). Жених 1864 года (№ 2,
# ai: 18 лет), невеста — Лукерья Андреевна Воробьёва; отец двух Татьян (рождения: 1865, женская № 2;
# ai: 1877, женская № 3), поручитель 1864 (№ 5), 1882 (№ 10) и 1893 (№ 4) годов.
person("timofej_borisovich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/1/member7", "timofej_borisovich"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/2/groom", "timofej_borisovich_kalugin"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/5/witness2", "timofej_borisovich_kalugin"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f2/father", "timofej_borisovich_kalugin"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f3/father", "timofej_borisovich_kalugin"),
       mention("r1:Эммануиловка/627-255-282/1882/marriage/10/witness1", "timofej_borisovich_kalugin"),
       mention("r1:Эммануиловка/627-255-396/1893/marriage/4/witness4", "timofej_borisovich_kalugin"),
       mention("r1:Эммануиловка/627-255-237/1877/marriage/7/witness4", "timofej_borisovich_kalugin"))

# ai: Лукерья, она же Гликерия, жена Тимофея Борисовича, мать Татьяны (рождение 1865, женская № 2) и
# ai: Игната, погребённого в 1874 году (мужская № 28) в 5 лет. С 1870 года записана солдаткой.
# ai: Восприемница 1865 (женская № 13), 1870 (женская № 25), 1872, 1874 и 1875 (мужская № 5) годов:
# ai: другой Лукерьи Андреевны Калугиной в книгах нет.
person("glikerija_andreevna_kalugina",
       mention("r1:Марьино/12-1-2117/1858/household/26/member6", "glikerija_andreevna_vorobeva"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/2/bride", "glikerija_andreevna_vorobeva"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f17/godmother", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f2/mother", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f13/godmother", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/f25/godmother", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f3/godmother", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/f16/godmother", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m15/godmother", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-213/1874/death/m28/relative1", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m18/godmother", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m5/godmother", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f3/mother", "glikerija_andreevna_kalugina"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m24/godmother", "glikerija_andreevna_kalugina"))

# ai: В сказке 1858 года (двор 20) ему 45½ лет; поручитель 1865 (№ 5), 1870 (№ 10) и 1872 (№ 8)
# ai: годов. Другого Ивана Ивановича Калугина сказка не знает.
person("ivan_ivanovich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/20/member1", "ivan_ivanovich_kalugin"),
       mention("r1:Эммануиловка/627-255-173/1865/marriage/5/witness1", "ivan_ivanovich_kalugin"),
       mention("r1:Эммануиловка/627-255-190/1870/marriage/10/witness1", "ivan_ivanovich_kalugin"),
       mention("r1:Эммануиловка/627-255-201/1872/marriage/8/witness3", "ivan_ivanovich_kalugin"))

# ai: Племянник Егора Фёдоровича (сказка 1858 года, двор 1, 7 лет), жених 1870 года (№ 6, 18 лет);
# ai: поручителем был его двоюродный брат Пётр Егорович. Отец Николая (рождение 1872, мужская № 23)
# ai: и Игната (1875, мужская № 5), поручитель 1876 года (№ 6).
person("vasilij_borisovich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/1/member8", "vasilij_borisovich"),
       mention("r1:Эммануиловка/627-255-190/1870/marriage/6/groom", "vasilij_borisovich_kalugin"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m23/father", "vasilij_borisovich_kalugin"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m5/father", "vasilij_borisovich_kalugin"),
       mention("r1:Эммануиловка/627-255-227/1876/marriage/6/witness2", "vasilij_borisovich_kalugin"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m24/father", "vasilij_borisovich_kalugin"))

# ai: Жена Василия Борисовича. Мать Игната (рождение 1875, мужская № 5) записана «Марья Михайлова»,
# ai: но в браке 1870 года и рождениях 1872 и 1877 годов у того же мужа она Марфа.
person("marfa_mihajlovna_kalugina",
       mention("r1:Эммануиловка/627-255-190/1870/marriage/6/bride", "marfa_mihajlovna"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m23/mother", "marfa_mihajlovna_kalugina"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m5/mother", "marija_mihajlovna_kalugina"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m24/mother", "marfa_mihajlovna_kalugina"))

# ai: Крестьянин-собственник, муж Степаниды Николаевны: отец Иулиании (рождение 1870, женская № 25;
# ai: погребена в 1874 году, женская № 25) и Георгия (1874, мужская № 18). Не путать со старшим
# ai: тёзкой `egor_fedorovich_kalugin`, погребённым в марте 1875 года: восприемник 1876 года
# ai: (мужская № 3) может быть только младшим. Восприемник 1874 года (мужская № 6) не сведён ни с
# ai: одним из двух.
person("egor_fedorovich_kalugin_2",
       mention("r1:Эммануиловка/627-255-190/1870/birth/f25/father", "egor_fedorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-213/1874/death/f25/relative1", "egor_fedorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m18/father", "egor_fedorovich_kalugin"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m3/godfather", "egor_fedorovich_kalugin"))

# ai: Восприемница 1876 года (женская № 9).
person("stepanida_nikolaevna_kalugina",
       mention("r1:Эммануиловка/627-255-190/1870/birth/f25/mother", "stepanida_nikolaevna_kalugina"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m18/mother", "stepanida_nikolaevna_kalugina"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/f9/godmother", "stepanida_nikolaevna_kalugina"))

person("juliana_egorovna_kalugina",
       mention("r1:Эммануиловка/627-255-190/1870/birth/f25/child", "juliana_egorovna_kalugina"),
       mention("r1:Эммануиловка/627-255-213/1874/death/f25/deceased", "juliana_egorovna"))

# ai: Пасынок Мирона Парфентьева, сын Лукерьи Дмитриевны: в сказке 1858 года (двор 12) ему 6 лет,
# ai: жених 1875 года (№ 3, 22 года). Жена — Пелагея Ивановна Толмачёва; с 1879 года он пишется и
# ai: «Толмачевъ», по жене. Отец Евдокии (рождение 1876, женская № 9) записан «Гаврилъ Петровъ», но
# ai: жена та же, а Гавриила Петровича в Марьине нет: видимо, описка.
person("gavriil_sergeevich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/12/member3", "gavriil_sergeevich"),
       mention("r1:Эммануиловка/627-255-219/1875/marriage/3/groom", "gavriil_sergeevich_kalugin"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/f9/father", "gavriil_petrovich_kalugin"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m13/godfather", "gavriil_sergeevich_kalugin"),
       mention("r1:Эммануиловка/627-255-272/1881/marriage/6/witness4", "gavriil_sergeevich_kalugin"),
       mention("r1:Эммануиловка/627-255-368/1890/marriage/5/witness4", "gavriil_sergeevich_kalugin"),
       mention("r1:Эммануиловка/627-255-237/1877/marriage/7/witness2", "gavriil_sergeevich_kalugin"),
       reject=[Reject(Name(patronymic="Петрович"))])

# ai: Сын Петра Егоровича: в сказке 1858 года (двор 1) ему 2 месяца. Жених 1876 года (№ 6, 18 лет),
# ai: невеста — Варвара Яковлевна Кузнецова из Жданной; восприемник того же года (женская № 9).
person("vasilij_petrovich_kalugin",
       mention("r1:Марьино/12-1-2117/1858/household/1/member3", "vasilij_petrovich_kalugin"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/f9/godfather", "vasilij_petrovich_kalugin"),
       mention("r1:Эммануиловка/627-255-227/1876/marriage/6/groom", "vasilij_petrovich_kalugin"))
