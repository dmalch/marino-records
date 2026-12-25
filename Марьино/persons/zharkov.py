# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: В сказке 1858 года (двор 6) — Феофан Борисов (26 лет) и жена Аксинья Васильева (18½); они же
# ai: родители Анны (рождение 1860, женская № 7) и Николая (1862, мужская № 27). Поручитель невесты
# ai: Дарьи Ивановны Жарковой в 1871 году (№ 7).
person("feofan_borisovich_zharkov",
       mention("r1:Марьино/12-1-2117/1858/household/6/member2", "feofan_borisovich_zharkov"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f7/father", "feofan_borisovich"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m27/father", "feofan_borisovich_zharkov"),
       mention("r1:Эммануиловка/627-255-171/1863/death/m1/relative1", "feofan_zharkov"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f25/father", "feofan_borisovich_zharkov"),
       mention("r1:Эммануиловка/627-255-195/1871/marriage/7/witness4", "feofan_borisovich_zharkov"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f7/father", "feofan_borisovich_zharkov"))

# ai: Жена Феофана Борисовича, мать Агафьи (рождение 1875, женская № 7).
person("ksenija_vasilevna_zharkova",
       mention("r1:Марьино/12-1-2117/1858/household/6/member8", "ksenija_vasilevna_zharkova"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f7/mother", "ksenija_vasilevna"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m27/mother", "ksenija_vasilevna_zharkova"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f25/mother", "ksenija_vasilevna_zharkova"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f7/mother", "ksenija_vasilevna_zharkova"))

# ai: Хозяин двора 6 в сказке 1858 года, поручитель 1861 года (№ 8). Восприемник 1863 года (женская
# ai: № 5).
person("boris_grigorevich_zharkov",
       mention("r1:Марьино/12-1-2117/1858/household/6/member1", "boris_grigorevich_zharkov"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/8/witness4", "boris_grigorevich_zharkov"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f5/godfather", "boris_grigorevich_zharkov"))

# ai: Сын Феофана Борисовича и Ксении Васильевны: родился 6.12.1862 (мужская № 27), погребён
# ai: 11.01.1863 (мужская № 1) в 1 месяц.
person("nikolaj_feofanovich_zharkov",
       mention("r1:Эммануиловка/627-255-169/1862/birth/m27/child", "nikolaj_feofanovich_zharkov"),
       mention("r1:Эммануиловка/627-255-171/1863/death/m1/deceased", "nikolaj_feofanovich_zharkov"))

# ai: Сын Ивана Григорьевича (сказка 1858 года, двор 6, 8½ лет), восприемник 1865 года (мужская № 7)
# ai: у двоюродной сестры Матроны Борисовны Воронкиной. С женой Надеждой Лукьяновной — отец Ивана
# ai: (рождение 1871, мужская № 6), Алексея (1872, мужская № 9), Василия (1874, мужская № 6),
# ai: Григория (1876, мужская № 3) и Татьяны (1879, женская № 2); поручитель невесты 1876 года (№
# ai: 3). Восприемник 1862 года (мужская № 27) не сведён: этому Якову было бы 13 лет.
person("jakov_ivanovich_zharkov",
       mention("r1:Марьино/12-1-2117/1858/household/6/member5", "jakov_ivanovich_zharkov"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m7/godfather", "jakov_ivanovich_zharkov"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/m6/father", "jakov_ivanovich_zharkov"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m9/father", "jakov_ivanovich_zharkov"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m6/father", "jakov_ivanovich_zharkov"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m3/father", "jakov_ivanovich_zharkov"),
       mention("r1:Эммануиловка/627-255-227/1876/marriage/3/witness4", "jakov_ivanovich_zharkov"),
       mention("r1:Эммануиловка/627-255-252/1879/birth/f2/father", "jakov_ivanovich_zharkov"))

# ai: Жена Якова Ивановича, мать Ивана (рождение 1871, мужская № 6), Алексея (1872, мужская № 9),
# ai: Василия (1874, мужская № 6), Григория (1876, мужская № 3) и Татьяны (1879, женская № 2).
# ai: Восприемница у Жарковых в 1875 году (женская № 7): фамилия там не прочтена, но другой Надежды
# ai: Лукьяновны в книгах нет.
person("nadezhda_lukjanovna_zharkova",
       mention("r1:Эммануиловка/627-255-195/1871/birth/m6/mother", "nadezhda_lukjanovna_zharkova"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m9/mother", "nadezhda_lukjanovna_zharkova"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m6/mother", "nadezhda_lukjanovna_zharkova"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f7/godmother", "nadezhda_lukjanovna"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m3/mother", "nadezhda_lukjanovna_zharkova"),
       mention("r1:Эммануиловка/627-255-252/1879/birth/f2/mother", "nadezhda_lukjanovna_zharkova"))
