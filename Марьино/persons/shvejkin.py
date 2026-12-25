# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("sergej_jakovlevich_shvejkin",
       mention("r1:Эммануиловка/627-255-388/1892/birth/m14/father", "sergej_jakovlevich_shvejkin"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/m45/father", "sergej_jakovlevich_shvejkin"))

person("stepan_maksimovich_shvejkin",
       mention("r1:Эммануиловка/627-255-359/1889/marriage/4/groom", "stepan_maksimovich_shvejkin"),
       mention("r1:Эммануиловка/627-255-359/1889/birth/f33/father", "stepan_maksimovich_shvejkin"))

person("tatjana_grigorevna_shvejkina",
       mention("r1:Эммануиловка/627-255-388/1892/birth/m14/mother", "tatjana_grigorevna_shvejkina"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/m45/mother", "tatjana_grigorevna_shvejkina"))

# ai: Жена Ивана Григорьевича Швейкина (мать в рождении 1865, женская № 14). Восприемница у Ивана
# ai: Ивановича и Татьяны Макаровны Мыльниковых (1871, женская № 1, фамилия неразборчива, и 1878,
# ai: мужская № 10) и у Акима Пантелеймоновича и Марины Никифоровны Коржевенковых (1870, мужская №
# ai: 11; 1872, женская № 8; 1875, женская № 13). Восприемница 1875 года (женская № 31), «девица», —
# ai: другая.
person("praskovja_petrovna_shvejkina",
       mention("r1:Эммануиловка/627-255-167/1861/marriage/10/bride", "praskovja_petrovna_konovalova"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f14/mother", "praskovja_petrovna_shvejkina"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/m11/godmother", "praskovja_petrovna_shvejkina"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/f1/godmother", "praskovja_petrovna"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f8/godmother", "praskovja_petrovna_shvejkina"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f13/godmother", "praskovja_petrovna_shvejkina"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/m10/godmother", "praskovja_petrovna_shvejkina"))

# ai: Солдатка, мать незаконнорождённого Алексея (рождение 1860, мужская № 19) и дочери Настасьи,
# ai: погребённой 17.06.1862 в 12 лет.
person("vassa_naumovna_shvejkina",
       mention("r1:Эммануиловка/627-255-165/1860/birth/m19/mother", "vassa_naumovna"),
       mention("r1:Эммануиловка/627-255-169/1862/death/f6/relative1", "vassa_naumovna_shvejkina"))

# ai: Жених 1861 года (№ 10, 32 года, первый брак) с Параскевой Петровной Коноваловой; отец
# ai: Елизаветы (рождение 1865, женская № 14; погребение, женская № 9). В сказке 1858 года — двор
# ai: 23.
person("ivan_grigorevich_shvejkin",
       mention("r1:Марьино/12-1-2117/1858/household/23/member4", "ivan_grigorevich_shvejkin"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/10/groom", "ivan_grigorevich_shvejkin"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f14/father", "ivan_grigorevich_shvejkin"),
       mention("r1:Эммануиловка/627-255-173/1865/death/f9/relative1", "ivan_shvejkin"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/10/witness2", "ivan_grigorevich_shvejkin"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m12/godfather", "ivan_grigorevich_shvejkin"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m17/godfather", "ivan_grigorevich_shvejkin"))

# ai: Сын Якова Фёдоровича, родился 30.07.1860 (мужская № 18), жених 1879 года (№ 9, 18 лет).
person("zahar_jakovlevich_shvejkin",
       mention("r1:Эммануиловка/627-255-165/1860/birth/m18/child", "zahar_jakovlevich_shvejkin"),
       mention("r1:Эммануиловка/627-255-252/1879/marriage/9/groom", "zahar_jakovlevich_shvejkin"))

# ai: «Аграфена Афонасьева», 39 лет, жена Ивана Сергеевича Морина в сказке 1858 года (двор 31),
# ai: восприемница 1864 года. Вдовой, в 67 лет, вышла за солдата Максима Григорьевича Швейкина (1884
# ai: № 10). Другой Агриппины Афанасьевны в книгах нет.
person("agrippina_afanasievna_morina",
       mention("r1:Марьино/12-1-2117/1858/household/31/member3", "agrippina_afanasievna_morina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f2/godmother", "agrippina_afanasievna_morina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m22/godmother", "agrippina_afanasievna_morina"),
       mention("r1:Эммануиловка/627-255-305/1884/marriage/10/bride", "agrippina_afanasievna_morina"),
       name=Name(surname="Швейкина", aliases=["Морина"]))

# ai: Родилась 18.08.1865 (женская № 14), погребена 17.09.1865 (женская № 9): возраст записан «2
# ai: нед», а от рождения прошло четыре.
person("elizaveta_ivanovna_shvejkina_1865",
       mention("r1:Эммануиловка/627-255-173/1865/birth/f14/child", "elizaveta_ivanovna_shvejkina"),
       mention("r1:Эммануиловка/627-255-173/1865/death/f9/deceased", "elizaveta_ivanovna"))

# ai: Билетный солдат, восприемник 1865 года у Ивана Ивановича Мыльникова (запись без номера), отец
# ai: Неониллы, погребённой в 1874 году (женская № 20) в 7 лет. В 1884 году (№ 10), в 61 год,
# ai: женился вторым браком на Агриппине Афанасьевне Мориной.
person("maksim_grigorevich_shvejkin",
       mention("r1:Эммануиловка/627-255-173/1865/birth/f_1/godfather", "maksim_grigorevich_shvejkin"),
       mention("r1:Эммануиловка/627-255-213/1874/death/f20/relative1", "maksim_grigorevich_shvejkin"),
       mention("r1:Эммануиловка/627-255-305/1884/marriage/10/groom", "maksim_grigorevich_shvejkin"))
