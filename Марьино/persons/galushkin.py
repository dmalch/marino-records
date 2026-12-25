# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Восприемница четверых детей Ивана Дмитриевича и Марии Гаврииловны Мыльниковых (1887–1894);
# ai: судя по отчеству, вероятно, сестра матери.
person("agafja_gavriilovna_galushkina",
       mention("r1:Эммануиловка/627-255-338/1887/birth/f2/godmother", "agafja_gavriilovna_galushkina"),
       mention("r1:Эммануиловка/627-255-359/1889/birth/m8/godmother", "agafja_gavriilovna_galushkina"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/f29/godmother", "agafja_gavriilovna_galushkina"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m6/godmother", "agafja_gavriilovna_galushkina"))

# ai: В сказке 1858 года (двор 19) — Антип Степанов (29 лет) и жена Агафья Фёдорова (25); они же
# ai: родители Татьяны (рождение 1860, женская № 3), Николая (1861, мужская № 18), Ирины (1871,
# ai: женская № 18) и второй Татьяны (род. 23.12.1874; книга 1875 года, женская № 1). Он же
# ai: поручитель 1870 (№ 10) и 1876 (№ 15) годов: других Степановичей среди Галушкиных, кроме его
# ai: брата Михаила, нет.
person("antip_stepanovich_galushkin",
       mention("r1:Марьино/12-1-2117/1858/household/19/member1", "antip_stepanovich_galushkin"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f3/father", "antip_stepanovich_galushkin"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m18/father", "antip_stepanovich_galushkin"),
       mention("r1:Эммануиловка/627-255-171/1863/death/m9/relative1", "antip_galushkin"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m2/father", "antip_stepanovich_galushkin"),
       mention("r1:Эммануиловка/627-255-190/1870/marriage/10/witness2", "antip_stepanovich_galushkin"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/f18/father", "antip_stepanovich_galushkin"),
       mention("r1:Эммануиловка/627-255-195/1871/death/f10/relative1", "antip_stepanovich_galushkin"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/9/witness4", "antip_stepanovich_galushkin"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f1/father", "antip_stepanovich_galushkin"),
       mention("r1:Эммануиловка/627-255-227/1876/marriage/15/witness3", "antip_stepanovich_galushkin"))

# ai: Жена Антипа Степановича, мать Ирины (рождение 1871, женская № 18).
person("agafja_fedorovna_galushkina",
       mention("r1:Марьино/12-1-2117/1858/household/19/member5", "agafja_fedorovna_galushkina"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f3/mother", "agafja_fedorovna_galushkina"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m18/mother", "agafja_fedorovna_galushkina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m2/mother", "agafja_fedorovna_galushkina"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/f18/mother", "agafja_fedorovna_galushkina"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f1/mother", "agafja_fedorovna_galushkina"))

# ai: Родилась 16.04.1871 (женская № 18), погребена 11.06.1871 в 2 месяца (женская № 10); отец в
# ai: обеих записях — Антип.
person("irina_antipovna_galushkina",
       mention("r1:Эммануиловка/627-255-195/1871/birth/f18/child", "irina_antipovna_galushkina"),
       mention("r1:Эммануиловка/627-255-195/1871/death/f10/deceased", "irina_antipovna"))

# ai: Сын Антипа Степановича: в сказке 1858 года (двор 19) ему четверть года, погребён 11.03.1863 в
# ai: 6 лет.
person("daniil_antipovich_galushkin",
       mention("r1:Марьино/12-1-2117/1858/household/19/member2", "daniil_antipovich_galushkin"),
       mention("r1:Эммануиловка/627-255-171/1863/death/m9/deceased", "daniil_antipovich_galushkin"))

# ai: Сын Антипа Степановича и Агафьи Фёдоровны, родился 2.01.1864 (мужская № 2). Он же «солдатъ
# ai: Василій Антиповъ Галушкинъ», отец Александры (рождение 1889, женская № 14), и восприемник 1891
# ai: года (мужская № 18).
person("vasilij_antipovich_galushkin",
       mention("r1:Эммануиловка/627-255-677/1864/birth/m2/child", "vasilij_antipovich_galushkin"),
       mention("r1:Эммануиловка/627-255-359/1889/birth/f14/father", "vasilij_antipovich_galushkin"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/m18/godfather", "vasilij_antipovich_galushkin"))
