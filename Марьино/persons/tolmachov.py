# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Жена Ивана Никитича Толмачёва (сказка 1858 года, двор 11), восприемница 1861 года (мужская №
# ai: 7).
person("evdokija_klimentovna_tolmacheva",
       mention("r1:Марьино/12-1-2117/1858/household/11/member6", "evdokija_klimentovna_tolmachova"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m7/godmother", "evdokija_klimentovna_tolmacheva"),
       name=Name(aliases=["Толмачова"]))

# ai: Сын Ивана Никитича «малаго» (сказка 1858 года, двор 11, 5 лет), погребён 10.04.1865 (мужская №
# ai: 5) в 12 лет; отец при погребении записан без отчества.
person("dmitrij_ivanovich_tolmachev",
       mention("r1:Марьино/12-1-2117/1858/household/11/member4", "dmitrij_ivanovich_tolmachov"),
       mention("r1:Эммануиловка/627-255-173/1865/death/m5/deceased", "dmitrij_ivanovich_tolmachev"),
       name=Name(aliases=["Толмачов"]))

person("ivan_nikitich_tolmachev_maly",
       mention("r1:Марьино/12-1-2117/1858/household/11/member3", "ivan_nikitich_tolmachov"),
       mention("r1:Эммануиловка/627-255-173/1865/death/m5/relative1", "ivan_tolmachev"),
       name=Name(aliases=["Толмачов"]))
