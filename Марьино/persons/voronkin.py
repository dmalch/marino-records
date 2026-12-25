# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("darja_filippovna_voronhina",
       mention("r1:Марьино/12-1-2117/1858/household/4/member8", "darja_filippovna_voronkina"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m9/mother", "darja_filippovna_voronkina"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f5/mother", "darja_filippovna_voronkina"))

# ai: Дочь Бориса Григорьевича Жаркова (сказка 1858 года, двор 6, 15½ лет), восприемница 1860 года
# ai: (женская № 7), жена Филиппа Яковлевича Воронкина, мать Георгия (рождение 1865, мужская № 7) и
# ai: Алексея (1875, мужская № 9).
person("matrona_borisovna_zharkova",
       mention("r1:Марьино/12-1-2117/1858/household/6/member7", "matrona_borisovna_zharkova"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f7/godmother", "matrona_borisovna_zharkova"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m24/mother", "matrona_borisovna_voronkina"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m7/mother", "matrona_borisovna_voronkina"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m9/mother", "matrona_borisovna_voronkina"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f21/mother", "matrona_borisovna_voronkina"),
       name=Name(surname="Воронкина", maiden="Жаркова"))

# ai: Родился 9.05.1871 (мужская № 20), погребён 15.02.1872 (мужская № 1) в 9 месяцев.
person("fedor_filippovich_voronkin",
       mention("r1:Эммануиловка/627-255-195/1871/birth/m20/child", "fedor_filippovich_voronkin"),
       mention("r1:Эммануиловка/627-255-201/1872/death/m1/deceased", "fedor_filippovich_voronkin"))

# ai: Поручитель (брак № 2) и восприемник (женская № 7) в апреле 1865 года.
person("ignatij_vasilevich_voronkin",
       mention("r1:Эммануиловка/627-255-173/1865/birth/f7/godfather", "ignatij_vasilevich_voronkin"),
       mention("r1:Эммануиловка/627-255-173/1865/marriage/2/witness3", "ignatij_vasilevich_voronkin"))
