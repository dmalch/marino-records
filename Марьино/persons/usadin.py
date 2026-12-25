# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Жена Ивана Ивановича Усадина (сказка 1858 года, двор 21), восприемница 1860 года (женская №
# ai: 5).
person("olga_maksimovna_usadina",
       mention("r1:Марьино/12-1-2117/1858/household/21/member4", "olga_maksimovna_usadina"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f5/godmother", "olga_maksimovna_usadina"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m32/godmother", "olga_maksimovna_usadina"))

# ai: Хозяин двора 21 в сказке 1858 года, восприемник 1863 года (женская № 14).
person("ivan_ivanovich_usadin",
       mention("r1:Марьино/12-1-2117/1858/household/21/member1", "ivan_ivanovich_usadin"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f14/godfather", "ivan_ivanovich_usadin"))

# ai: Незаконнорождённый сын солдатки Татьяны Меркуловны Усадиной: родился 18.06.1864 (мужская №
# ai: 15), погребён 27.11.1865 (мужская № 10), возраст записан «1 годъ 6 мѣс».
person("ivan_1864_usadin",
       mention("r1:Эммануиловка/627-255-677/1864/birth/m15/child", "ivan"),
       mention("r1:Эммануиловка/627-255-173/1865/death/m10/deceased", "ivan_usadin"))

person("tatjana_merkurievna_usadina",
       mention("r1:Эммануиловка/627-255-677/1864/birth/m15/mother", "tatjana_merkurievna"),
       mention("r1:Эммануиловка/627-255-173/1865/death/m10/relative1", "tatjana_merkurievna_usadina"))
