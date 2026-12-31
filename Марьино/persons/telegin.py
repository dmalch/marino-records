# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ekaterina_petrovna_telegina",
       mention("r1:Эммануиловка/627-255-476/1899/birth/m35/mother", "ekaterina_petrovna_telegin-motygina"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/m6/mother", "ekaterina_petrovna_telegina"),
       mention("r1:Эммануиловка/627-255-559/1905/birth/f6/mother", "ekaterina_petrovna_telegina"),
       name=Name(surname="Телегина", aliases=["Телегин-Мотыгина"]))

# ai: Урождённая Дёмочкина из Завидной, невеста Ивана Егоровича Телегина (1876 № 15, 18 лет).
person("evdokija_semenovna_telegina",
       mention("r1:Эммануиловка/627-255-227/1876/marriage/15/bride", "evdokija_semenovna_demochkina"),
       mention("r1:Эммануиловка/627-255-282/1882/birth/m1/mother", "evdokija_semenovna_telegina"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/m18/mother", "evdokija_semenovna_telegina"))

# ai: Жених 1876 года (№ 15, 20 лет); жена, Евдокия Семёновна, та же, что в записях 1882 и 1891
# ai: годов. В 1894 году жена — уже Параскева Григорьевна.
person("ivan_egorovich_telegin",
       mention("r1:Эммануиловка/627-255-227/1876/marriage/15/groom", "ivan_egorovich_telegin"),
       mention("r1:Эммануиловка/627-255-282/1882/birth/m1/father", "ivan_egorovich_telegin"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/m18/father", "ivan_egorovich_telegin"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m27/father", "ivan_egorovich_telegin"),
       mention("r1:Марьино/12-1-2117/1858/household/29/member2", "ivan_egorovich_telegin"))

person("nikita_grigorevich_telegin",
       mention("r1:Эммануиловка/627-255-476/1899/birth/m35/father", "nikita_grigorevich_telegin-motygin"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/m6/father", "nikita_grigorevich_telegin"),
       mention("r1:Эммануиловка/627-255-559/1905/birth/f6/father", "nikita_grigorevich_telegin"),
       name=Name(surname="Телегин", aliases=["Телегин-Мотыгин"]))

person("sergej_ivanovich_telegin",
       mention("r1:Эммануиловка/627-255-378/1891/birth/m18/child", "sergej_ivanovich_telegin"),
       mention("r1:Эммануиловка/627-279-27/1910/marriage/7/groom", "sergej_ivanovich_telegin"),
       mention("r1:Эммануиловка/627-279-47/1912/birth/m29/father", "sergej_ivanovich_telegin"))

# ai: Солдат: «рядовой» в 1860 году, «билетный» в 1862-м, поручитель 1876 года (№ 15). Его жена Анна
# ai: записана с тремя отчествами: Иванова, Петрова и Родионова, — это одна женщина.
person("stepan_fedorovich_telegin",
       mention("r1:Эммануиловка/627-255-165/1860/birth/f5/father", "stepan_fedorovich_telegin"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f15/father", "stepan_fedorovich_telegin"),
       mention("r1:Эммануиловка/627-255-227/1876/marriage/15/witness4", "stepan_fedorovich_telegin"))

# ai: Жена солдата Степана Фёдоровича Телегина под тремя отчествами: Иванова (рождение 1860, женская
# ai: № 5), Петрова (1862, женская № 15) и Родионова (погребение дочери Веры в 1864 году и своё,
# ai: 1871, женская № 16, 40 лет, «отъ родовъ»).
person("anna_ivanovna_telegina",
       mention("r1:Эммануиловка/627-255-165/1860/birth/f5/mother", "anna_ivanovna_telegina"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f15/mother", "anna_petrovna_telegina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m2/godmother", "anna_rodionovna_telegina"),
       mention("r1:Эммануиловка/627-255-677/1864/death/f3/relative1", "anna_rodionovna_telegina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m22/mother", "anna_rodionovna_telegina"),
       mention("r1:Эммануиловка/627-255-195/1871/death/f16/deceased", "anna_rodionovna_telegina"),
       name=Name(aliases=["Петровна", "Родионовна"]))

# ai: В сказке 1858 года (двор 29) — Егор Фёдоров (35½ лет) и жена Аксинья Феофанова
# ai: (35). Их дочь Татьяна (рождение 1864, женская № 2) погребена 15.05.1864 как дочь «Егора
# ai: Кулешова»: Кулешовы — уличная фамилия Телегиных. Жена погребена в 1876 году (женская № 4).
person("egor_fedorovich_telegin",
       mention("r1:Марьино/12-1-2117/1858/household/29/member1", "egor_fedorovich_telegin"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f2/father", "egor_fedorovich_telegin"),
       mention("r1:Эммануиловка/627-255-677/1864/death/f9/relative1", "egor_kuleshov"),
       mention("r1:Эммануиловка/627-255-227/1876/death/f4/relative1", "egor_fedorovich_telegin"),
       name=Name(aliases=["Кулешов", "Тельгин"]))

# ai: Жена Егора Фёдоровича: в сказке 1858 года ей 35 лет, погребена 7.05.1876 (женская № 4),
# ai: возраст записан 46 лет.
person("ksenija_feofanovna_telegina",
       mention("r1:Марьино/12-1-2117/1858/household/29/member4", "ksenija_feofanovna_telegina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f2/mother", "ksenija_feofanovna_telegina"),
       mention("r1:Эммануиловка/627-255-227/1876/death/f4/deceased", "ksenija_feofanovna_telegina"),
       name=Name(aliases=["Тельгина"]))

person("tatjana_egorovna_telegina",
       mention("r1:Эммануиловка/627-255-677/1864/birth/f2/child", "tatjana_egorovna_telegina"),
       mention("r1:Эммануиловка/627-255-677/1864/death/f9/deceased", "tatjana_egorovna"),
       name=Name(aliases=["Кулешова"]))

# ai: С Акилиной Онисимовной — жених и невеста 1862 года (№ 6), родители Марии (рождение 1864,
# ai: женская № 17), Анны (1865, женская № 13) и Сергия (1874, мужская № 15, погребён в том же году,
# ai: мужская № 27). В 1864 году он «Петръ Феодоровъ Кулешовъ»: Кулешовы — уличная фамилия
# ai: Телегиных.
person("petr_fedorovich_telegin",
       mention("r1:Эммануиловка/627-255-169/1862/marriage/6/groom", "petr_fedorovich_telegin"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f17/father", "petr_fedorovich_kuleshov"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f13/father", "petr_fedorovich_telegin"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m15/father", "petr_fedorovich_telegin"),
       mention("r1:Эммануиловка/627-255-213/1874/death/m27/relative1", "petr_fedorovich_telegin"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m12/father", "petr_fedorovich_telegin"),
       mention("r1:Эммануиловка/627-255-237/1877/death/m11/relative1", "petr_fedorovich_telegin"),
       name=Name(surname="Телегин", aliases=["Кулешов"]))

# ai: Жена Петра Фёдоровича, мать Анны (рождение 1865, женская № 13).
person("akilina_onisimovna_telegina",
       mention("r1:Эммануиловка/627-255-169/1862/marriage/6/bride", "akilina_onisimovna_tezina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f17/mother", "akilina_onisimovna_kuleshova"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f13/mother", "akilina_onisimovna_telegina"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m15/mother", "akilina_onisimovna_telegina"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m12/mother", "akilina_onisimovna_telegina"),
       name=Name(surname="Телегина", aliases=["Кулешова"]))

# ai: Дочь Степана Фёдоровича и Анны: родилась 30.08.1862 (женская № 15), погребена 7.01.1864,
# ai: возраст записан «1 г. 6 мес»; при погребении названа мать.
person("vera_stepanovna_telegina",
       mention("r1:Эммануиловка/627-255-169/1862/birth/f15/child", "vera_stepanovna_telegina"),
       mention("r1:Эммануиловка/627-255-677/1864/death/f3/deceased", "vera"))

person("sergej_petrovich_telegin",
       mention("r1:Эммануиловка/627-255-213/1874/birth/m15/child", "sergej_petrovich_telegin"),
       mention("r1:Эммануиловка/627-255-213/1874/death/m27/deceased", "sergej_petrovich_telegin"))

# ai: Сын Петра Фёдоровича и Акилины Онисимовны: родился 17.03.1877 (мужская № 12), погребён
# ai: 6.08.1877 (мужская № 11) в 5 месяцев.
person("vasilij_petrovich_telegin",
       mention("r1:Эммануиловка/627-255-237/1877/birth/m12/child", "vasilij_petrovich_telegin"),
       mention("r1:Эммануиловка/627-255-237/1877/death/m11/deceased", "vasilij_petrovich_telegin"))
