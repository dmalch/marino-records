# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Внук Ефтея (сказка 1858 года, двор 2, 31½ лет). Первая жена — Авдотья Спиридонова, мать Ивана
# ai: (рождение 1860, мужская № 16), погребена в 1864 году; вторая — Параскева Агафонова, мать
# ai: Евдокии (1872, женская № 7). Его сын Григорий погребён в 1876 году (мужская № 4).
person("stepan_ivanovich_epishkin",
       mention("r1:Марьино/12-1-2117/1858/household/2/member3", "stepan_ivanovich_epishkin"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m16/father", "stepan_ivanovich_epishkin"),
       mention("r1:Эммануиловка/627-255-677/1864/death/f18/relative1", "stepan_evtekin"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f7/father", "stepan_ivanovich_epishkin"),
       mention("r1:Эммануиловка/627-255-227/1876/death/m4/relative1", "stepan_ivanovich_epishkin"),
       name=Name(aliases=["Евтекин"]))

person("evdokija_spiridonovna_epishkina",
       mention("r1:Марьино/12-1-2117/1858/household/2/member8", "evdokija_spiridonovna_epishkina"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m16/mother", "evdokija_spiridonovna_epishkina"),
       mention("r1:Эммануиловка/627-255-677/1864/death/f18/deceased", "evdokija_spiridonovna_evtekina"),
       name=Name(aliases=["Евтекина"]))

# ai: Глава двора 9 в сказке 1858 года (41½ лет, жена Марья Дмитриева, 42). В метрике семья записана
# ai: «Лузгины»: так при погребении его детей Александра (11.09.1864, 18 лет) и Марины (18.09.1864,
# ai: 15 лет), умерших от горячки. Отец Дарьи (рождение 1838, женская № 20) — он же: пара сходится
# ai: по именам и возрастам. Самой Дарьи в его дворе 1858 года нет; возможно, это «Дарья Филипова»,
# ai: 19½ лет, жена Игната во дворе 4, но они не сведены.
person("filipp_vasilevich_epishkin",
       mention("r1:Шаморга/627-255-79/1838/birth/f20/father", "filipp_vasilevich_epishkin"),
       mention("r1:Марьино/12-1-2117/1858/household/9/member1", "filipp_vasilevich_epishkin"),
       mention("r1:Эммануиловка/627-255-677/1864/death/f16/relative1", "filipp_luzgin"),
       name=Name(surname="Епишкин", aliases=["Лузгин"]))

# ai: Жена Филиппа Васильевича: в сказке 1858 года (двор 9) ей 42 года, погребена 3.12.1871 в 57
# ai: лет, мать Дарьи (рождение 1838, женская № 20). Другой Марьи Дмитриевны Епишкиной в книгах нет.
person("marija_dmitrievna_epishkina",
       mention("r1:Шаморга/627-255-79/1838/birth/f20/mother", "marija_dmitrievna_epishkina"),
       mention("r1:Марьино/12-1-2117/1858/household/9/member3", "marija_dmitrievna_epishkina"),
       mention("r1:Эммануиловка/627-255-195/1871/death/f19/deceased", "marija_dmitrievna_epishkina"),
       name=Name(surname="Епишкина"))

person("aleksandr_filippovich_epishkin",
       mention("r1:Марьино/12-1-2117/1858/household/9/member2", "aleksandr_filippovich_epishkin"),
       mention("r1:Эммануиловка/627-255-677/1864/death/m16/deceased", "aleksandr_filippovich_luzgin"),
       name=Name(surname="Епишкин", aliases=["Лузгин"]))

person("marina_filippovna_epishkina",
       mention("r1:Марьино/12-1-2117/1858/household/9/member4", "marina_filippovna_epishkina"),
       mention("r1:Эммануиловка/627-255-677/1864/death/f16/deceased", "marina_filippovna"),
       name=Name(maiden="Епишкина", aliases=["Лузгина"]))

# ai: Вдова Ивана Ефтеевича (сказка 1858 года, двор 2, «сноха Ефтея Васильева», 60½ лет), погребена
# ai: 5.05.1865 «Евтякиной», по имени свёкра, в 79 лет. Мать незаконнорождённого Герасима (рождение
# ai: 6.03.1838, мужская № 17), «вдова», — вероятно, она же: другой вдовы Степаниды Михайловны в
# ai: Марьине сказка не знает, но книг 1840–1857 годов нет, и тёзку, умершую до 1858 года, исключить
# ai: нельзя.
person("stepanida_mihajlovna_epishkina",
       mention("r1:Шаморга/627-255-79/1838/birth/m17/mother", "stepanida_mihajlovna_epishkina"),
       mention("r1:Марьино/12-1-2117/1858/household/2/member6", "stepanida_mihajlovna_epishkina"),
       mention("r1:Эммануиловка/627-255-173/1865/death/f6/deceased", "stepanida_mihajlovna_evtjakina"),
       name=Name(surname="Епишкина", aliases=["Евтякина"]))

# ai: В сказке 1858 года (двор 2, 34½ лет) отмечен «в острог», но вернулся: восприемник 1865 года
# ai: (мужская № 18), погребён в 1885 году (мужская № 3) в 60 лет.
person("zahar_ivanovich_epishkin",
       mention("r1:Марьино/12-1-2117/1858/household/2/member2", "zahar_ivanovich_epishkin"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m18/godfather", "zahar_ivanovich_epishkin"))

person("darja_filippovna_epishkina",
       mention("r1:Эммануиловка/627-255-201/1872/birth/m3/godmother", "darja_filippovna_epishkina"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m3/godmother", "darja_filippovna_epishkina"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m12/godmother", "darja_filippovna_epishkina"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m17/godmother", "darja_filippovna_epishkina"))

# ai: Сын Степана Ивановича: в сказке 1858 года (двор 2) ему четверть года, погребён 30.03.1876
# ai: (мужская № 4) в 18 лет, от чахотки.
person("grigorij_stepanovich_epishkin",
       mention("r1:Марьино/12-1-2117/1858/household/2/member4", "grigorij_stepanovich_epishkin"),
       mention("r1:Эммануиловка/627-255-227/1876/death/m4/deceased", "grigorij_stepanovich_epishkin"))

# ai: Муж Агриппины Васильевой, погребённой в 1839 году в 53 года (женская № 24), и отец жениха того
# ai: же года Никиты Васильева (брак № 13).
person("vasilij_aleksandrovich_epishkin",
       mention("r1:Шаморга/627-255-83/1839/death/f24/relative1", "vasilij_aleksandrovich_epishkin"),
       mention("r1:Шаморга/627-255-83/1839/marriage/13/relative1", "vasilij_aleksandrovich_epishkin"))

# ai: Восприемник 1838 года (мужская № 1), погребён 19.08.1839 (мужская № 16) в 40 лет.
person("semen_evteevich_epishkin",
       mention("r1:Шаморга/627-255-79/1838/birth/m1/godfather", "semen_evteevich_epishkin"),
       mention("r1:Шаморга/627-255-83/1839/death/m16/deceased", "semen_evteevich_epishkin"))
