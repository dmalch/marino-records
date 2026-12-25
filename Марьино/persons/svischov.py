# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ivan_mihajlovich_svischov",
       mention("r1:Эммануиловка/627-279-56/1913/marriage/1/groom", "ivan_mihajlovich_svischov"),
       mention("r1:Эммануиловка/627-279-65/1914/birth/m4/father", "ivan_mihajlovich_svischev"),
       name=Name(aliases=["Свищов"]))

# ai: Младший из двух братьев Козьм в сказке 1858 года (двор 15, 17½ лет): жених 1861 года (№ 4, 19
# ai: лет, первый брак), а старший уже был женат. Крестьянин-собственник, жена Евдокия Васильевна;
# ai: отец Григория (1863), Степана (1872, мужская № 10) и Михаила (1874, мужская № 16). Старший —
# ai: `kuzma_kirillovich_svischov_starshij`.
person("kuzma_kirillovich_svischov",
       mention("r1:Марьино/12-1-2117/1858/household/15/member5", "kuzma_kirillovich_svischov"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/4/groom", "kuzma_kirillovich_svischov"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m31/father", "kuzma_kirillovich_svischev"),
       mention("r1:Эммануиловка/627-255-171/1863/death/m21/relative1", "kuzma_kirillovich_svischov"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m30/father", "kuzma_kirillovich_svischov"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m10/father", "kuzma_kirillovich_svischev"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m16/father", "kuzma_kirillovich_svischev"),
       name=Name(maiden="Свищов"))

# ai: Родился 14.11.1863 (мужская № 31), погребён 7.12.1863 (мужская № 21) в 1 месяц.
person("grigorij_kuzmich_svischov",
       mention("r1:Эммануиловка/627-255-171/1863/birth/m31/child", "grigorij_kuzmich_svischev"),
       mention("r1:Эммануиловка/627-255-171/1863/death/m21/deceased", "grigorij_kuzmich_svischov"),
       name=Name(maiden="Свищов"))

# ai: В сказке 1858 года (двор 15) ему 56 лет; отец Михаила и двух Козьм. Погребённый 11.07.1870
# ai: (мужская № 13) «Кириллъ Константиновъ Свищевъ», 70 лет, — вероятно, он: отчество там читается
# ai: неуверенно, а другого Кирилла Свищова в книгах нет.
person("kirill_klimentovich_svischov",
       mention("r1:Марьино/12-1-2117/1858/household/15/member1", "kirill_klimentovich_svischov"),
       mention("r1:Эммануиловка/627-255-190/1870/death/m13/deceased", "kirill_konstantinovich_svischev"),
       name=Name(patronymic="Климентович", maiden="Свищов", aliases=["Константинович"]))

# ai: Жена Кирилла Климентовича: в сказке 1858 года (двор 15) ей 56 лет, погребена 4.12.1875
# ai: (женская № 17) вдовой в 74 года.
person("anna_ivanovna_svischova",
       mention("r1:Марьино/12-1-2117/1858/household/15/member6", "anna_ivanovna_svischova"),
       mention("r1:Эммануиловка/627-255-219/1875/death/f17/deceased", "anna_ivanovna_svischeva"),
       name=Name(maiden="Свищова"))

# ai: Старший из двух братьев Козьм в сказке 1858 года (двор 15, 21½ лет), муж Зиновии Фёдоровны;
# ai: позже солдат. Поручитель 1876 (№ 6) и 1877 (№ 14) годов — «солдатъ», а младший,
# ai: `kuzma_kirillovich_svischov`, остался крестьянином.
person("kuzma_kirillovich_svischov_starshij",
       mention("r1:Марьино/12-1-2117/1858/household/15/member4", "kuzma_kirillovich_svischov"),
       mention("r1:Эммануиловка/627-255-227/1876/marriage/6/witness1", "kuzma_kirillovich_svischev"),
       mention("r1:Эммануиловка/627-255-237/1877/marriage/14/witness3", "kuzma_kirillovich_svischev"),
       name=Name(maiden="Свищов"))
