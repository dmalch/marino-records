# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

# ai: Сын Ивана Дмитриевича и Марии Гаврииловны, участник Первой мировой войны.
person("vasilij_ivanovich_mylnikov_1889",
       mention("r1:Эммануиловка/627-255-359/1889/birth/m8/child", "vasilij_ivanovich_mylnikov"),
       mention("r1:Марьино/card/wwi/chelovek_donesenie15163516/person", "vasilij_ivanovich_mylnikov"),
       mention("r1:Марьино/card/wwi/chelovek_gospital21331364/person", "vasilij_ivanovich_mylnikov"))

# ai: Сын Ивана Дмитриевича и Марии Гаврииловны. В списке избирателей 1917 года — № 401, 21 год;
# ai: перед ним, под № 400, брат Василий, р. 1889, 27 лет.
person("mihail_ivanovich_mylnikov_1896",
       mention("r1:Эммануиловка/627-255-436/1896/birth/m26/child", "mihail_ivanovich_mylnikov"),
       mention("r1:Марьино/card/wwi/chelovek_gospital22325086/person", "mihail_ivanovich_mylnikov"),
       mention("r1:Марьино/1068-1-1884/1917/listed/401/person", "mihail_ivanovich_mylnikov"))

person("aleksandra_sergeevna_shvejkina",
       mention("r1:Эммануиловка/627-255-452/1897/marriage/17/bride", "aleksandra_sergeevna_shvejkina"),
       mention("r1:Эммануиловка/627-255-461/1898/birth/f14/mother", "aleksandra_sergeevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-503/1901/birth/f29/mother", "aleksandra_sergeevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/m18/mother", "aleksandra_sergeevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/m16/mother", "aleksandra_sergeevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/m15/mother", "aleksandra_sergeevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-37/1911/birth/f7/mother", "aleksandra_sergeevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-37/1911/birth/f8/mother", "aleksandra_sergeevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-56/1913/birth/f18/mother", "aleksandra_sergeevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-83/1916/birth/m1/mother", "aleksandra_sergeevna_mylnikova"))

person("anastasija_daniilovna_golovacheva",
       mention("r1:Эммануиловка/627-255-338/1887/marriage/8/bride", "anastasija_daniilovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/m30/mother", "anastasija_daniilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m7/mother", "anastasija_daniilovna_mylnikova"))

person("anastasija_ivanovna_mylnikova",
       mention("r1:Эммануиловка/627-255-195/1871/birth/f1/child", "anastasija_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-378/1891/marriage/4/bride", "anastasija_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f2/mother", "anastasija_ivanovna_kukushkina"),
       mention("r1:Эммануиловка/627-255-396/1893/birth/f31/mother", "anastasija_ivanovna_kukushkina"))

# ai: Дочь Ивана Ивановича и Татьяны Макаровны Мыльниковых: родилась в 1880 году (женская № 16),
# ai: умерла в 1882-м (женская № 14); отец в записи о смерти — «Иван Мыльников», возраст не
# ai: читается.
person("agrippina_ivanovna",
       mention("r1:Эммануиловка/627-255-260/1880/birth/f16/child", "agrippina_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-282/1882/death/f14/deceased", "agrippina_ivanovna"))

person("darja__mylnikova",
       mention("r1:Эммануиловка/627-279-8/1908/birth/f13/child", "darja_egorovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-8/1908/death/f6/deceased", "darja_egorovna"))

# ai: Дочь Семёна Ивановича Мыльникова, старшая из двух с этим именем: родилась в 1886 году (женская
# ai: № 17), умерла в 1887-м (женская № 2) в 2 месяца. Младшая — `ekaterina_semenovna_2`.
person("ekaterina_semenovna",
       mention("r1:Эммануиловка/627-255-327/1886/birth/f17/child", "ekaterina_semenovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-338/1887/death/f2/deceased", "ekaterina_semenovna"))

# ai: Дочь Семёна Ивановича и Натальи Васильевны Мыльниковых, младшая из двух с этим именем:
# ai: родилась в 1891 году (женская № 36), умерла в 1910-м (женская № 15); возраст в записи о смерти
# ai: не указан.
person("ekaterina_semenovna_2",
       mention("r1:Эммануиловка/627-255-378/1891/birth/f36/child", "ekaterina_semenovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/m16/godmother", "ekaterina_semenovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/m15/godmother", "ekaterina_semenovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-27/1910/death/f15/deceased", "ekaterina_semenovna"))

# ai: Родилась 1.11.1891 (женская № 29), умерла 7.12.1891 (женская № 19) в 1 месяц; отец в обеих
# ai: записях — Иван Дмитриевич Мыльников.
person("stepanida_ivanovna",
       mention("r1:Эммануиловка/627-255-378/1891/birth/f29/child", "stepanida_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-378/1891/death/f19/deceased", "stepanida_ivanovna"))

person("dmitrij_arefievich_mylnikov",
       mention("r1:Марьино/12-1-2117/1858/household/17/member2", "dmitrij_arefievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m9/father", "dmitrij_arefievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f5/father", "dmitrij_arefievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-173/1865/marriage/2/witness2", "dmitrij_arefievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-368/1890/death/m8/deceased", "dmitrij_arefievich_mylnikov"))

# ai: «Егор» и «Георгий» — одно имя, и в списке избирателей 1917 года Егор Иванович Мыльников один
# ai: (№ 376, 41 год). Дети 1897–1914 годов идут одним рядом, восприемники у них одни и те же:
# ai: Иничковы, Калугины, Мыльниковы.
person("egor_ivanovich_mylnikov",
       mention("r1:Эммануиловка/627-255-244/1878/birth/m10/child", "georgij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-436/1896/marriage/5/groom", "egor_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/f12/father", "egor_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/m2/father", "egor_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-503/1901/birth/m15/father", "georgij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/f1/father", "georgij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/m7/father", "egor_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-578/1907/death/m7/relative1", "egor_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/f13/father", "egor_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-8/1908/death/f6/relative1", "egor_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-17/1909/birth/m24/father", "georgij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-47/1912/birth/f14/father", "egor_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-65/1914/birth/f23/father", "egor_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-503/1901/death/m6/relative1", "georgij_ivanovich_mylnikov"))

# ai: В сказке 1858 года (двор 17) — «Егоръ Николаевъ, приемышъ Алексея Абрамова», 11½ лет. Жених
# ai: 1864 года «Егор Яковлев Мыльников», 18 лет, — он же: возраст сходится, а невеста, Пелагея
# ai: Александровна Шелинова, — единственная Пелагея Александровна замужем за Мыльниковым; «Яковлев»
# ai: — ошибка писца. Не позже 1874 года он стал солдатом, и невеста 1884 года (№ 6) — его вдова,
# ai: «солдатка». Его погребения в книгах прихода нет: вероятно, умер на службе.
person("egor_nikolaevich_mylnikov",
       mention("r1:Марьино/12-1-2117/1858/household/17/member4", "egor_nikolaevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m9/godfather", "egor_nikolaevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/7/groom", "egor_jakovlevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-195/1871/death/m4/relative1", "egor_nikolaevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-195/1871/death/m5/relative1", "egor_nikolaevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/m28/father", "egor_nikolaevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-252/1879/birth/f2/godfather", "egor_nikolaevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-260/1880/birth/m14/father", "egor_nikolaevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-272/1881/marriage/6/witness3", "egor_nikolaevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-282/1882/marriage/13/witness1", "egor_nikolaevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-282/1882/birth/f12/father", "egor_nikolaevich_mylnikov"),
       name=Name(aliases=["Яковлевич"]))

person("evdokija_dmitrievna_mylnikova",
       mention("r1:Марьино/12-1-2117/1858/household/17/member11", "evdokija_dmitrievna_mylnikova"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/9/bride", "evdokija_dmitrievna_mylnikova"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m14/mother", "evdokija_dmitrievna_golovacheva"))

person("evdokija_grigorevna_stryshkova",
       mention("r1:Эммануиловка/627-255-578/1907/marriage/6/bride", "evdokija_grigorevna_stryshkova"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/m2/mother", "evdokija_grigorevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-27/1910/birth/m25/mother", "evdokija_grigorevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-47/1912/birth/m24/mother", "evdokija_grigorevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-65/1914/birth/f21/mother", "evdokija_grigorevna_mylnikova"))

person("georgij__mylnikov",
       mention("r1:Эммануиловка/627-255-563/1906/birth/m7/child", "georgij_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-578/1907/death/m7/deceased", "georgij_egorovich_mylnikov"))

person("irina_semenovna_mylnikova",
       mention("r1:Эммануиловка/627-255-411/1894/birth/f12/child", "irina_semenovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-56/1913/marriage/1/bride", "irina_semenovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-65/1914/birth/m4/mother", "irina_semenovna_svischeva"),
       name=Name(aliases=["Свищова"]))

# ai: Родился 18.02.1860. Другого Ивана Дмитриевича Мыльникова в Марьине нет: в списке избирателей
# ai: 1917 года он один (№ 377, 58 лет). Его дочь Параскева (рождение 1882, женская № 16) приходится
# ai: на промежуток между детьми 1880 и 1884 годов.
person("ivan_dmitrievich_mylnikov",
       mention("r1:Эммануиловка/627-255-165/1860/birth/m9/child", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/m7/godfather", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-244/1878/marriage/15/groom", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-260/1880/birth/f25/father", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-282/1882/birth/f16/father", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-305/1884/birth/m18/father", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-327/1886/death/m10/relative1", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-338/1887/birth/f2/father", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-359/1889/birth/m8/father", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/m22/father", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/f29/father", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-378/1891/death/f19/relative1", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m6/father", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/f12/godfather", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/m26/father", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-452/1897/death/m17/relative1", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/f24/father", "ivan_dmitrievich_mylnikov"),
       mention("r1:Эммануиловка/627-279-27/1910/death/m6/relative1", "ivan_dmitrievich_mylnikov"))

person("ivan_ivanovich_mylnikov",
       mention("r1:Марьино/12-1-2117/1858/household/17/member5", "ivan_ivanovich"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f1/father", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m11/father", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-677/1864/death/m14/relative1", "ivan_mylnikov"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f14/godfather", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f_1/father", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/f1/father", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/f2/father", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f31/father", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/m10/father", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-260/1880/birth/f16/father", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-282/1882/death/f14/relative1", "ivan_mylnikov"),
       mention("r1:Эммануиловка/627-255-305/1884/death/f8/relative1", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-388/1892/death/m11/deceased", "ivan_ivanovich_mylnikov"))

person("ivan_semenovich_mylnikov",
       mention("r1:Эммануиловка/627-255-244/1878/birth/m7/child", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/f12/godfather", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-452/1897/marriage/17/groom", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-461/1898/birth/f14/father", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/m2/godfather", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-503/1901/death/f8/relative1", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-503/1901/birth/m15/godfather", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-503/1901/birth/f29/father", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/m18/father", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/m16/father", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/f13/godfather", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/m15/father", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-37/1911/birth/f7/father", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-37/1911/birth/f8/father", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-56/1913/birth/f18/father", "ivan_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-83/1916/birth/m1/father", "ivan_semenovich_mylnikov"))

# ai: Жена Ивана Дмитриевича Мыльникова. В записи о рождении 1882 года (женская № 16) она «Мария
# ai: Иванова», но семья Ивана Дмитриевича в Марьине одна, и ребёнок приходится на промежуток между
# ai: её детьми 1880 и 1884 годов. В списке избирателей 1917 года — «Мария Гаврилова», 58 лет (№
# ai: 378).
person("marija_gavriilovna_schukina",
       mention("r1:Эммануиловка/627-255-244/1878/marriage/15/bride", "marija_gavriilovna_schukina"),
       mention("r1:Эммануиловка/627-255-260/1880/birth/m5/godmother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-260/1880/birth/f25/mother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-282/1882/birth/f16/mother", "marija_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-305/1884/birth/m18/mother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-338/1887/birth/f2/mother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-350/1888/birth/f15/godmother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-359/1889/birth/m8/mother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/m22/mother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/f29/mother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f27/godmother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m6/mother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/f2/godmother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/m26/mother", "marija_gavriilovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/f24/mother", "marija_gavriilovna_mylnikova"),
       mention("r1:Марьино/1068-1-1884/1917/listed/378/person", "marija_gavriilovna_mylnikova"),
       name=Name(aliases=["Ивановна"]))

person("matrona_jakovlevna_mylnikova",
       mention("r1:Марьино/12-1-2117/1858/household/17/member9", "matrona_jakovlevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m9/mother", "matrona_jakovlevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f5/mother", "matrona_jakovlevna_mylnikova"))

person("natalja_vasilevna_moiseeva",
       mention("r1:Марьино/12-1-2117/1858/household/10/member10", "natalja_vasilevna_moiseeva"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/10/bride", "natalja_vasilevna_moiseeva"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f29/mother", "natalja_vasilevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/m7/mother", "natalja_vasilevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-260/1880/birth/f24/mother", "natalja_vasilevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-292/1883/birth/f17/mother", "natalja_vasilevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-327/1886/birth/f17/mother", "natalja_vasilevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-350/1888/birth/m5/mother", "natalja_vasilevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/f36/mother", "natalja_vasilevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/f12/mother", "natalja_vasilevna_mylnikova"))

person("nikolaj__mylnikov",
       mention("r1:Эммануиловка/627-255-305/1884/birth/m18/child", "nikolaj_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-327/1886/death/m10/deceased", "nikolaj_ivanovich_mylnikov"))

person("nikolaj_egorovich_mylnikov",
       mention("r1:Эммануиловка/627-255-436/1896/marriage/4/groom", "nikolaj_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/m9/godfather", "nikolaj_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-461/1898/birth/m4/father", "nikolaj_grigorevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/f29/godfather", "nikolaj_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/f31/father", "nikolaj_georgievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-518/1902/death/f6/relative1", "nikolaj_georgievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-530/1903/birth/m6/father", "nikolaj_georgievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-530/1903/death/m3/relative1", "nikolaj_georgievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/f3/father", "nikolaj_georgievich_mylnikov"),
       mention("r1:Эммануиловка/627-255-578/1907/birth/m6/father", "nikolaj_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/m28/godfather", "nikolaj_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-17/1909/birth/f21/father", "nikolaj_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-56/1913/birth/f5/father", "nikolaj_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-56/1913/birth/m20/godfather", "nikolaj_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-65/1914/birth/f28/godfather", "nikolaj_egorovich_mylnikov"),
       name=Name(patronymic="Георгиевич"),
       reject=[Reject(Name(patronymic="Григорьевич")), Reject(Name(patronymic="Егорович"))])

person("pavel__mylnikov",
       mention("r1:Эммануиловка/627-255-378/1891/birth/m22/child", "pavel_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-27/1910/death/m6/deceased", "pavel_ivanovich_mylnikov"))

# ai: Жена Егора Николаевича. Невеста 1864 года, Пелагея Александровна Шелинова из Алеменева, 19
# ai: лет, — она же. В записи 1882 года (женская № 12) она «Пелагея Петрова» — ошибка писца: муж тот
# ai: же, что в 1871 году (мужская № 28).
person("pelageja_aleksandrovna_mylnikova",
       mention("r1:Эммануиловка/627-255-677/1864/marriage/7/bride", "pelageja_aleksandrovna_shelinova"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/m28/mother", "pelageja_aleksandrovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-213/1874/death/m26/relative1", "pelageja_mylnikova"),
       mention("r1:Эммануиловка/627-255-260/1880/birth/m14/mother", "pelageja_aleksandrovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-282/1882/birth/f12/mother", "pelageja_petrovna_mylnikova"),
       name=Name(aliases=["Петровна"]))

# ai: Родился 12.12.1871 (мужская № 28), умер 26.10.1874 (мужская № 26) в 3 года; мать в обеих
# ai: записях — Пелагея.
person("pavel_egorovich_mylnikov",
       mention("r1:Эммануиловка/627-255-195/1871/birth/m28/child", "pavel_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-213/1874/death/m26/deceased", "pavel_mylnikov"))

person("pelageja_aleksandrovna_mylnikova_2",
       mention("r1:Эммануиловка/627-255-305/1884/marriage/6/bride", "pelageja_aleksandrovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-327/1886/birth/m24/mother", "pelageja_aleksandrovna_muraveva"))

# ai: Отец двух дочерей по имени Екатерина: первая родилась в 1886 году и умерла в 1887-м, вторая
# ai: родилась в 1891 году и умерла в 1910-м. В записях о смерти обеих он назван полностью.
person("semen_ivanovich_mylnikov",
       mention("r1:Эммануиловка/627-255-213/1874/marriage/10/groom", "semen_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f29/father", "semen_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/m7/father", "semen_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-260/1880/birth/f24/father", "semen_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-292/1883/birth/f17/father", "semen_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-327/1886/birth/f17/father", "semen_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-338/1887/death/f2/relative1", "semen_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-350/1888/birth/m5/father", "semen_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/f36/father", "semen_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/f12/father", "semen_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-27/1910/death/f15/relative1", "semen_ivanovich_mylnikov"))

person("stepanida_petrovna_moiseeva",
       mention("r1:Эммануиловка/627-255-436/1896/marriage/4/bride", "stepanida_petrovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/f10/godmother", "stepanida_petrovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-461/1898/birth/m4/mother", "stepanida_petrovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/f31/mother", "stepanida_petrovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-530/1903/birth/m6/mother", "stepanida_petrovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/f3/mother", "stepanida_petrovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-578/1907/birth/m6/mother", "stepanida_petrovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-17/1909/birth/f21/mother", "stepanida_petrovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-37/1911/birth/m1/godmother", "stepanida_petrovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-56/1913/birth/f5/mother", "stepanida_petrovna_mylnikova"))

person("tatjana_makarovna_mylnikova",
       mention("r1:Марьино/12-1-2117/1858/household/17/member13", "tatjana_makarovna"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m9/godmother", "tatjana_makarovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f1/mother", "tatjana_makarovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m11/mother", "tatjana_makarovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f_1/mother", "tatjana_makarovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/f1/mother", "tatjana_makarovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/f2/mother", "tatjana_makarovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f31/mother", "tatjana_makarovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/m10/mother", "tatjana_makarovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-260/1880/birth/f16/mother", "tatjana_makarovna_mylnikova"))

person("tatjana_pavlovna_vorobeva",
       mention("r1:Эммануиловка/627-255-563/1906/marriage/5/bride", "tatjana_pavlovna_vorobeva"),
       mention("r1:Эммануиловка/627-255-578/1907/birth/m14/mother", "tatjana_pavlovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/m28/mother", "tatjana_pavlovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-37/1911/birth/f7/godmother", "tatjana_pavlovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-56/1913/birth/f18/godmother", "tatjana_pavlovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-56/1913/birth/m20/mother", "tatjana_pavlovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-65/1914/birth/f28/mother", "tatjana_pavlovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-83/1916/birth/m1/godmother", "tatjana_pavlovna_mylnikova"))

# ai: Жена Егора Ивановича Мыльникова, дочь Тимофея Борисовича Калугина. В записи 1906 года (мужская
# ai: № 7) она «Татьяна Борисова»: писец поставил отчество её отца. Восприемница у троих детей
# ai: Захара Назаровича и Екатерины Тимофеевны, своей сестры.
person("tatjana_timofeevna_kalugina",
       mention("r1:Эммануиловка/627-255-237/1877/birth/f3/child", "tatjana_timofeevna_kalugina"),
       mention("r1:Эммануиловка/627-255-436/1896/marriage/5/bride", "tatjana_timofeevna_kalugina"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/f12/mother", "tatjana_timofeevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/m28/godmother", "tatjana_timofeevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/m2/mother", "tatjana_timofeevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/m49/godmother", "tatjana_timofeevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-503/1901/birth/m15/mother", "tatjana_timofeevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/m1/godmother", "tatjana_timofeevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/f1/mother", "tatjana_timofeevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/m7/mother", "tatjana_borisovna_mylnikova"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/f13/mother", "tatjana_timofeevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-17/1909/birth/m24/mother", "tatjana_timofeevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-47/1912/birth/f14/mother", "tatjana_timofeevna_mylnikova"),
       mention("r1:Эммануиловка/627-279-65/1914/birth/f23/mother", "tatjana_timofeevna_mylnikova"),
       name=Name(aliases=["Борисовна"]))

person("timofej__mylnikov",
       mention("r1:Эммануиловка/627-255-530/1903/birth/m6/child", "timofej_nikolaevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-530/1903/death/m3/deceased", "timofej_nikolaevich_mylnikov"))

person("varvara__mylnikova",
       mention("r1:Эммануиловка/627-255-219/1875/birth/f31/child", "varvara_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-305/1884/death/f8/deceased", "varvara_ivanovna"))

person("varvara__mylnikova_2",
       mention("r1:Эммануиловка/627-255-487/1900/birth/f31/child", "varvara_nikolaevna_mylnikova"),
       mention("r1:Эммануиловка/627-255-518/1902/death/f6/deceased", "varvara_nikolaevna"))

person("vasilij__mylnikov",
       mention("r1:Эммануиловка/627-255-677/1864/birth/m11/child", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-677/1864/death/m14/deceased", "vasilij_ivanovich_mylnikov"))

person("vasilij_ivanovich_mylnikov",
       mention("r1:Эммануиловка/627-255-338/1887/marriage/8/groom", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/m30/father", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-396/1893/death/m5/relative1", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m6/godfather", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m7/father", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/f14/godfather", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/f24/godfather", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-578/1907/marriage/6/groom", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/m2/father", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-27/1910/birth/m25/father", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-47/1912/birth/m24/father", "vasilij_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-65/1914/birth/f21/father", "vasilij_ivanovich_mylnikov"))

person("vasilij_semenovich_mylnikov",
       mention("r1:Эммануиловка/627-255-350/1888/birth/m5/child", "vasilij_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-563/1906/marriage/5/groom", "vasilij_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-578/1907/birth/m14/father", "vasilij_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/m28/father", "vasilij_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-56/1913/birth/m20/father", "vasilij_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-65/1914/death/m4/relative1", "vasilij_semenovich_mylnikov"),
       mention("r1:Эммануиловка/627-279-65/1914/birth/f28/father", "vasilij_semenovich_mylnikov"))

person("agafja_ivanovna",
       mention("r1:Эммануиловка/627-255-461/1898/birth/f14/child", "agafja_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-503/1901/death/f8/deceased", "agafja_ivanovna"))

person("ivan_ivanovich_mylnikov_2",
       mention("r1:Эммануиловка/627-255-411/1894/birth/m6/child", "ivan_ivanovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-452/1897/death/m17/deceased", "ivan_ivanovich_mylnikov"))

person("ivan_vasilevich_mylnikov",
       mention("r1:Эммануиловка/627-255-388/1892/birth/m30/child", "ivan_vasilevich_mylnikov"),
       mention("r1:Эммануиловка/627-255-396/1893/death/m5/deceased", "ivan_vasilevich_mylnikov"))

person("ivan_vasilevich_mylnikov_2",
       mention("r1:Эммануиловка/627-279-56/1913/birth/m20/child", "ivan_vasilevich_mylnikov"),
       mention("r1:Эммануиловка/627-279-65/1914/death/m4/deceased", "ivan_vasilevich_mylnikov"))

# ai: В сказке 1858 года — двор 17, умерла в 1877 году.
person("ekaterina_ivanovna_mylnikova",
       mention("r1:Марьино/12-1-2117/1858/household/17/member12", "ekaterina_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m6/godmother", "ekaterina_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m18/godmother", "ekaterina_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-237/1877/death/f15/deceased", "ekaterina_ivanovna_mylnikova"))

person("aleksej_avraamovich_mylnikov",
       mention("r1:Марьино/12-1-2117/1858/household/17/member3", "aleksej_avraamovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-237/1877/death/f15/relative1", "aleksej_avraamovich_mylnikov"))

person("arefij_mylnikov",
       mention("r1:Марьино/12-1-2117/1858/household/17/member1", "arefij_avraamovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-165/1860/death/f16/relative1", "arefij_mylnikov"),
       mention("r1:Эммануиловка/627-255-173/1865/death/m3/deceased", "arefij_avraamovich_mylnikov"))

person("fevronija_dmitrievna_mylnikova",
       mention("r1:Марьино/12-1-2117/1858/household/17/member7", "fevronija_dmitrievna_mylnikova"),
       mention("r1:Эммануиловка/627-255-165/1860/death/f16/deceased", "fevronija_dmitrievna_mylnikova"))

person("georgij_georgievich_mylnikov",
       mention("r1:Эммануиловка/627-279-17/1909/birth/m24/child", "georgij_georgievich_mylnikov"),
       mention("r1:Марьино/card/wwii/kld-card_uchet_officer13824728/person", "georgij_georgievich_mylnikov"))

person("sergej_ivanovich_mylnikov",
       mention("r1:Эммануиловка/627-255-563/1906/birth/m16/child", "sergej_ivanovich_mylnikov"),
       mention("r1:Марьино/card/wwii/person-hero98989270/person", "sergej_ivanovich_mylnikov"))

# ai: О нём три копии одного донесения о потерях 1943 года.
person("grigorij_vasilevich_mylnikov",
       mention("r1:Эммануиловка/627-279-8/1908/birth/m2/child", "grigorij_vasilevich_mylnikov"),
       mention("r1:Марьино/card/wwii/person-hero104040550/person", "grigorij_vasilevich_mylnikov"),
       mention("r1:Марьино/card/wwii/person-hero104040550~b/person", "grigorij_vasilevich_mylnikov"),
       mention("r1:Марьино/card/wwii/person-hero104040550~c/person", "grigorij_vasilevich_mylnikov"))

person("ivan_ivanovich_mylnikov_1908",
       mention("r1:Эммануиловка/627-279-8/1908/birth/m15/child", "ivan_ivanovich_mylnikov"),
       mention("r1:Марьино/card/wwii/person-hero104040676/person", "ivan_ivanovich_mylnikov"))

person("ivan_vasilevich_mylnikov_1910",
       mention("r1:Эммануиловка/627-279-27/1910/birth/m25/child", "ivan_vasilevich_mylnikov"),
       mention("r1:Марьино/card/wwii/person-hero123331846/person", "ivan_vasilevich_mylnikov"))

# ai: Сын Егора Ивановича и Татьяны Тимофеевны: родился в 1899 году (мужская № 2), погребён в 1901-м
# ai: (мужская № 6), где отец назван Георгием. Один ребёнок — решение владельца, 31.12.2026.
person("ivan_egorovich_mylnikov",
       mention("r1:Эммануиловка/627-255-476/1899/birth/m2/child", "ivan_egorovich_mylnikov"),
       mention("r1:Эммануиловка/627-255-503/1901/death/m6/deceased", "ivan_georgievich_mylnikov"),
       reject=[Reject(Name(patronymic="Георгиевич"))])
