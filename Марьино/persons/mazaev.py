# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: С женой Евдокией Степановной — во дворе 27 сказки 1858 года; они же родители Николая (рождение
# ai: 1865, мужская № 26), Дарьи (1870, женская № 10), Ивана (1872, мужская № 3), Павла (1875,
# ai: мужская № 3) и ребёнка 1878 года. Восприемник 1865 года (женская № 13).
person("nikita_miheevich_mazaev",
       mention("r1:Марьино/12-1-2117/1858/household/27/member2", "nikita_miheevich_mazaev"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m36/father", "nikita_miheevich_mazaev"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f13/godfather", "nikita_miheevich_mazaev"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m26/father", "nikita_miheevich_mazaev"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/f10/father", "nikita_miheevich_mazaev"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m3/father", "nikita_miheevich_mazaev"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/4/witness2", "nikita_miheevich_mazaev"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m3/father", "nikita_miheevich_mazaev"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/f27/father", "nikita_miheevich_mazaev"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m17/father", "nikita_miheevich_mazaev"))

# ai: Жена Никиты Михеевича во дворе 27 сказки 1858 года и мать его детей 1865–1878 годов.
person("evdokija_stepanovna_mazaeva",
       mention("r1:Марьино/12-1-2117/1858/household/27/member7", "evdokija_stepanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m36/mother", "evdokija_stepanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m26/mother", "evdokija_stepanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/f10/mother", "evdokija_stepanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m3/mother", "evdokija_stepanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m3/mother", "evdokija_stepanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/f27/mother", "evdokija_stepanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m17/mother", "evdokija_stepanovna_mazaeva"))

# ai: В сказке 1858 года (двор 27) ему 42 года; восприемник 1864 года (женская № 2).
person("uvar_averkievich_mazaev",
       mention("r1:Марьино/12-1-2117/1858/household/27/member3", "uvar_averkievich_mazaev"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f2/godfather", "uvar_averkievich_mazaev"))

# ai: Сын Уара (сказка 1858 года, двор 27, 12 лет), восприемник 1865 года у Никиты Михеевича из того
# ai: же двора (мужская № 26). Первая жена — Александра Михайловна, мать Ивана (рождение 1871,
# ai: мужская № 16; погребён в 1875 году, мужская № 4). В 1874 году (№ 4), в 29 лет, женился вторым
# ai: браком на Матроне Ивановне Овсянкиной; их дети — Василий (род. 28.12.1874; книга 1875 года,
# ai: мужская № 1) и Иван (1876, мужская № 13).
person("nikifor_uvarovich_mazaev",
       mention("r1:Марьино/12-1-2117/1858/household/27/member4", "nikifor_uvarovich_mazaev"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m26/godfather", "nikifor_uvarovich_mazaev"),
       mention("r1:Эммануиловка/627-255-190/1870/marriage/10/witness3", "nikifor_uvarovich_mazaev"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/m16/father", "nikifor_uvarovich_mazaev"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/4/groom", "nikifor_uvarovich_mazaev"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m1/father", "nikifor_uvarovich_mazaev"),
       mention("r1:Эммануиловка/627-255-219/1875/death/m4/relative1", "nikifor_mazaev"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m13/father", "nikifor_uvarovich_mazaev"))

# ai: Дочь Уара (сказка 1858 года, двор 27, 5 лет), восприемница у брата Никифора в 1871 году
# ai: (мужская № 16).
person("olga_uvarovna_mazaeva",
       mention("r1:Марьино/12-1-2117/1858/household/27/member9", "olga_uvarovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/m16/godmother", "olga_uvarovna_mazaeva"))

# ai: Дочь Ивана Прокофьевича Овсянкина (сказка 1858 года, двор 8, 3 года), невеста Никифора
# ai: Уваровича Мазаева (1874 № 4, 21 год), мать Василия (род. 28.12.1874; книга 1875 года, мужская
# ai: № 1) и Ивана (1876, мужская № 13), восприемница у Воронкиных в 1875 году (мужская № 9).
person("matrona_ivanovna_mazaeva",
       mention("r1:Марьино/12-1-2117/1858/household/8/member6", "matrona_ivanovna_ovsjankina"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/4/bride", "matrona_ivanovna_ovsjankina"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m1/mother", "matrona_ivanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m9/godmother", "matrona_ivanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m13/mother", "matrona_ivanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f21/godmother", "matrona_ivanovna_mazaeva"))

# ai: Родился 11.04.1871 (мужская № 16), мать Александра Михайловна; погребён 26.02.1875 (мужская №
# ai: 4) в 4 года. Не путать с братом по отцу, Иваном 1876 года рождения.
person("ivan_nikiforovich_mazaev_1871",
       mention("r1:Эммануиловка/627-255-195/1871/birth/m16/child", "ivan_nikiforovich_mazaev"),
       mention("r1:Эммануиловка/627-255-219/1875/death/m4/deceased", "ivan_nikiforovich_mazaev"))

# ai: Жена Уара, мать Никифора: в сказке 1858 года (двор 27) ей 37½ лет, погребена 18.07.1875
# ai: (женская № 13) вдовой в 55 лет. Рождение по обеим записям — около 1820 года.
person("marija_ivanovna_mazaeva",
       mention("r1:Марьино/12-1-2117/1858/household/27/member8", "marija_ivanovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-219/1875/death/f13/deceased", "marija_ivanovna_mazaeva"))
