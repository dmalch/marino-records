# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Зять Фёдора Фёдоровича Воробейкина (сказка 1858 года, двор 24, 42 года), жена Авдотья Фёдорова
# ai: (31½); они же родители Егора (рождение 1862, мужская № 12).
person("mihail_efimovich_vorobev",
       mention("r1:Марьино/12-1-2117/1858/household/24/member2", "mihail_efimovich"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m12/father", "mihail_efimovich_vorobev"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/9/witness1", "mihail_efimovich_vorobev"))

person("evdokija_fedorovna_vorobeva",
       mention("r1:Марьино/12-1-2117/1858/household/24/member6", "evdokija_fedorovna"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m7/godmother", "evdokija_fedorovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m12/mother", "evdokija_fedorovna_vorobeva"))

# ai: В сказке 1858 года (двор 3) отдан в рекруты в 1854 году; восприемник 1862 года (мужская № 12),
# ai: «билетный солдатъ», и 1872 года (женская № 3).
person("mihail_anikievich_vorobev",
       mention("r1:Марьино/12-1-2117/1858/household/3/member7", "mihail_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m12/godfather", "mihail_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f3/godfather", "mihail_anikievich_vorobev"))

# ai: Жена Андрея Тимофеевича Воробьёва (сказка 1858 года, двор 26), восприемница 1860 года (мужская
# ai: № 16).
person("praskovja_zaharovna_vorobeva",
       mention("r1:Марьино/12-1-2117/1858/household/26/member5", "praskovja_zaharovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m16/godmother", "praskovja_zaharovna_vorobeva"))

# ai: Изот, он же Зот: в сказке 1858 года (двор 3) ему 29½ лет. Восприемник 1861 года (мужская № 9),
# ai: отец Марии (рождение 1865, женская № 7) и Николая (1870, мужская № 17), поручитель 1875 года
# ai: (№ 3). В сказке жена — Настасья, видимо, первая: погребена 6.10.1861 (женская № 12; отчество
# ai: там Васильева). В метриках с 1863 года — Агриппина Яковлевна, вероятно, вторая.
person("izot_anikievich_vorobev",
       mention("r1:Марьино/12-1-2117/1858/household/3/member5", "izot_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m9/godfather", "izot_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-167/1861/death/f12/relative1", "izot_vorobev"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m25/father", "izot_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f7/father", "izot_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-173/1865/death/f10/relative1", "izot_vorobev"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/m17/father", "izot_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-219/1875/marriage/3/witness3", "izot_anikievich_vorobev"))

# ai: Хозяин двора 3 в сказке 1858 года (51½ лет), поручитель 1861 года (№ 10).
person("grigorij_vasilevich_vorobev",
       mention("r1:Марьино/12-1-2117/1858/household/3/member1", "grigorij_vasilevich_vorobev"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/10/witness2", "grigorij_vasilevich_vorobev"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/11/witness2", "grigorij_vasilevich_vorobev"))

# ai: В сказке 1858 года (двор 3) ему 16½ лет; жених 1863 года (№ 1, 21 год, первый брак), невеста —
# ai: Анна Фёдоровна. Их дети — Агафья (рождение 1871, женская № 4), Анастасия, погребённая в 1874
# ai: году (женская № 24) одного года от роду, и Пелагея (1876, женская № 16).
person("roman_anikievich_vorobev",
       mention("r1:Марьино/12-1-2117/1858/household/3/member9", "roman_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/1/groom", "roman_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/f4/father", "roman_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-213/1874/death/f24/relative1", "roman_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/f16/father", "roman_anikievich_vorobev"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f27/father", "roman_anikievich_vorobev"))

# ai: Урождённая Лозина из Мануилова, невеста Романа Аникиевича Воробьёва (1863 № 1, 19 лет), мать
# ai: Агафьи (рождение 1871, женская № 4) и Пелагеи (1876, женская № 16).
person("anna_fedorovna_vorobeva",
       mention("r1:Эммануиловка/627-255-171/1863/marriage/1/bride", "anna_fedorovna_lozina"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/f4/mother", "anna_fedorovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/f16/mother", "anna_fedorovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f27/mother", "anna_fedorovna_vorobeva"))

# ai: В сказке 1858 года (двор 3) ему 13 лет; жених 1863 года (№ 4, 19 лет, первый брак),
# ai: восприемник 1876 года (женская № 16) у двоюродного брата Романа Аникиевича.
person("timofej_grigorevich_vorobev",
       mention("r1:Марьино/12-1-2117/1858/household/3/member2", "timofej_grigorevich_vorobev"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/4/groom", "timofej_grigorevich_vorobev"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/f16/godfather", "timofej_grigorevich_vorobev"))

# ai: Сын Михаила Ефимовича (сказка 1858 года, двор 24, 14½ лет), жених 1863 года (№ 6, 21 год).
# ai: Восприемник 1870 года (мужская № 5) у сестры Агафьи Михайловны Моисеевой, отец Феодора
# ai: (рождение 1872, мужская № 13; погребение, мужская № 5). Жена, Мария Семёновна, погребена в
# ai: 1874 году (женская № 5).
person("vasilij_mihajlovich_vorobev",
       mention("r1:Марьино/12-1-2117/1858/household/24/member3", "vasilij_mihajlovich"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/6/groom", "vasilij_mihajlovich_vorobev"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/m5/godfather", "vasilij_mihajlovich_vorobev"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m13/father", "vasilij_mihajlovich_vorobev"),
       mention("r1:Эммануиловка/627-255-201/1872/death/m5/relative1", "vasilij_mihajlovich_vorobev"),
       mention("r1:Эммануиловка/627-255-213/1874/death/f5/relative1", "vasilij_vorobev"))

# ai: Родился 20.05.1872 (мужская № 13), погребён 3.08.1872 (мужская № 5) в 2 месяца.
person("fedor_vasilevich_vorobev",
       mention("r1:Эммануиловка/627-255-201/1872/birth/m13/child", "fedor_vasilevich_vorobev"),
       mention("r1:Эммануиловка/627-255-201/1872/death/m5/deceased", "fedor_vasilevich_vorobev"))

# ai: Урождённая Горина из Ржавца, невеста Василия Михайловича Воробьёва (1863 № 6, 19 лет), мать
# ai: Феодора (рождение 1872, мужская № 13), восприемница 1863 (мужская № 24) и 1865 (женская № 14,
# ai: мужская № 26) годов. Погребена 6.04.1874, возраст записан 38 лет.
person("marija_semenovna_vorobeva",
       mention("r1:Эммануиловка/627-255-171/1863/marriage/6/bride", "marija_semenovna_gorina"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m24/godmother", "marija_semenovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f14/godmother", "marija_semenovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m26/godmother", "marija_semenovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m13/mother", "marija_semenovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-213/1874/death/f5/deceased", "marija_semenovna_vorobeva"))

# ai: Жена Изота Аникиевича, мать Павла (рождение 1863, мужская № 25), Марии (1865, женская № 7) и
# ai: Николая (1870, мужская № 17). В сказке 1858 года его жена — Настасья Яковлевна, 28½ лет;
# ai: Настасья, жена «Зота Воробьева», погребена 6.10.1861 (женская № 12). Агриппина, вероятно,
# ai: вторая жена, с первой она не сведена.
person("agrippina_jakovlevna_vorobeva",
       mention("r1:Эммануиловка/627-255-171/1863/birth/m25/mother", "agrippina_jakovlevna_vorobeva"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f7/mother", "agrippina_jakovlevna_vorobeva"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/m17/mother", "agrippina_jakovlevna_vorobeva"))

# ai: Родилась 1.04.1865 (женская № 7), погребена 20.09.1865 (женская № 10), возраст записан «6
# ai: мѣс».
person("marija_izotovna_vorobeva_1865",
       mention("r1:Эммануиловка/627-255-173/1865/birth/f7/child", "marija_izotovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-173/1865/death/f10/deceased", "marija_izotovna"))

# ai: В сказке 1858 года (двор 4) ей 6 лет; восприемница 1870 года (женская № 10), девица; невеста
# ai: Михаила Михайловича Воробьёва (1871 № 1), мать Василия (рождение 1876, мужская № 7). В 1872
# ai: году (мужская № 9) — уже «Марія Яковлева Воробьева», по мужу.
person("marija_jakovlevna_voronkina",
       mention("r1:Марьино/12-1-2117/1858/household/4/member7", "marija_jakovlevna_voronkina"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/f10/godmother", "marija_jakovlevna_voronkina"),
       mention("r1:Эммануиловка/627-255-195/1871/marriage/1/bride", "marija_jakovlevna_voronkina"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m9/godmother", "marija_jakovlevna_vorobeva"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m13/mother", "marija_jakovlevna_vorobeva"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m7/mother", "marija_jakovlevna_vorobeva"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m25/mother", "marija_jakovlevna_vorobeva"),
       name=Name(surname="Воробьева", maiden="Воронкина"))

# ai: Солдат, поручитель невесты 1870 года (№ 6), отец Павла (погребён в 1870 году, мужская № 18),
# ai: Надежды (рождение 1872, женская № 3) и Натальи (1874, женская № 16; погребена в том же году,
# ai: женская № 22). Жена — Варвара Степановна, в 1878 году солдатская вдова.
person("jakov_timofeevich_vorobev",
       mention("r1:Эммануиловка/627-255-190/1870/marriage/6/witness4", "jakov_timofeevich_vorobev"),
       mention("r1:Эммануиловка/627-255-190/1870/death/m18/relative1", "jakov_timofeevich_vorobev"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f3/father", "jakov_timofeevich_vorobev"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/f16/father", "jakov_timofeevich_vorobev"),
       mention("r1:Эммануиловка/627-255-213/1874/death/f22/relative1", "jakov_timofeevich_vorobev"))

# ai: В сказке 1858 года (двор 26) ему 68½ лет. Погребённый 21.06.1870 (мужская № 10) «… Воробьевъ»,
# ai: 81 год, — вероятно, он: имя и отчество там не читаются, но его жена Варвара Дмитриевна в
# ai: декабре того же года погребена вдовой.
person("timofej_avraamovich_vorobev",
       mention("r1:Марьино/12-1-2117/1858/household/26/member1", "timofej_avraamovich_vorobev"),
       mention("r1:Эммануиловка/627-255-190/1870/death/m10/deceased", "vorobev"))

# ai: Жена Тимофея Авраамовича: в сказке 1858 года (двор 26) ей 67½ лет, погребена 9.12.1870
# ai: (женская № 15) вдовой, возраст записан 75 лет.
person("varvara_dmitrievna_vorobeva",
       mention("r1:Марьино/12-1-2117/1858/household/26/member4", "varvara_dmitrievna_vorobeva"),
       mention("r1:Эммануиловка/627-255-190/1870/death/f15/deceased", "varvara_dmitrievna_vorobeva"))

# ai: Сын Михаила Ефимовича (сказка 1858 года, двор 24, 7½ лет), брат Василия и Агафьи. Жених 1871
# ai: года (№ 1, 19 лет), невеста — Мария Яковлевна Воронкина; отец Ивана (рождение 1874, мужская №
# ai: 13) и Василия (1876, мужская № 7).
person("mihail_mihajlovich_vorobev",
       mention("r1:Марьино/12-1-2117/1858/household/24/member4", "mihail_mihajlovich"),
       mention("r1:Эммануиловка/627-255-195/1871/marriage/1/groom", "mihail_mihajlovich_vorobev"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/f2/godfather", "mihail_mihajlovich_vorobev"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m13/father", "mihail_mihajlovich_vorobev"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m7/father", "mihail_mihajlovich_vorobev"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f26/godfather", "mihail_mihajlovich_vorobev"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m25/father", "mihail_mihajlovich_vorobev"))

# ai: Жена солдата Якова Тимофеевича Воробьёва, мать Надежды (рождение 1872, женская № 3) и Натальи
# ai: (1874, женская № 16).
person("varvara_stepanovna_vorobeva",
       mention("r1:Эммануиловка/627-255-201/1872/birth/f3/mother", "varvara_stepanovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/f16/mother", "varvara_stepanovna_vorobeva"))

# ai: Родилась и погребена в 1874 году.
person("natalja_jakovlevna_vorobeva",
       mention("r1:Эммануиловка/627-255-213/1874/birth/f16/child", "natalja_jakovlevna_vorobeva"),
       mention("r1:Эммануиловка/627-255-213/1874/death/f22/deceased", "natalja_jakovlevna"))

# ai: «Крестьянская жена», восприемница у Якова Ивановича и Надежды Лукьяновны Жарковых в 1874
# ai: (мужская № 6) и 1876 (мужская № 3) годах, оба раза вместе с Егором Фёдоровичем Калугиным.
# ai: Восприемница Мария Иванова Воробьёва у них же в 1879 (женская № 2) и 1881 (мужская № 16) годах
# ai: пока не сведена.
person("marija_ivanovna_vorobeva",
       mention("r1:Эммануиловка/627-255-213/1874/birth/m6/godmother", "marija_ivanovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m3/godmother", "marija_ivanovna_vorobeva"))

# ai: В сказке 1858 года (двор 3) ему 49½ лет; отец Изота, Кирилла, Романа и Андрея. Погребён
# ai: 30.06.1876 (мужская № 7), возраст записан 75 лет.
person("anikij_vasilevich_vorobev",
       mention("r1:Марьино/12-1-2117/1858/household/3/member4", "anikij_vasilevich_vorobev"),
       mention("r1:Эммануиловка/627-255-227/1876/death/m7/deceased", "anikij_vasilevich_vorobev"))

# ai: Сын Михаила Ефимовича и Евдокии Фёдоровны, родился 18.05.1862 (мужская № 12). Восприемник 1876
# ai: года (мужская № 5) у сестры Агафьи Михайловны Моисеевой, ему шёл четырнадцатый год.
person("egor_mihajlovich_vorobev",
       mention("r1:Эммануиловка/627-255-169/1862/birth/m12/child", "egor_mihajlovich_vorobev"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m5/godfather", "egor_mihajlovich_vorobev"))

# ai: Жених 1876 года (№ 7), восприемник 1877 года (женская № 27). Погребённый в 1879 году (мужская
# ai: № 9), 24 года, — возможно, он же, но не сведён; восприемник 1915 года (женская № 22) — тёзка.
person("ivan_nikolaevich_vorobev",
       mention("r1:Эммануиловка/627-255-227/1876/marriage/7/groom", "ivan_nikolaevich_vorobev"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f27/godfather", "ivan_nikolaevich_vorobev"))
