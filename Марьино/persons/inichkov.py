# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Дочь Ивана Ивановича и Татьяны Макаровны Мыльниковых, 1874 года рождения: невесте 1894 года 20
# ai: лет. Её старшей сестре и тёзке, рождённой в 1865 году, было бы 29.
person("anna_ivanovna_mylnikova",
       mention("r1:Эммануиловка/627-255-213/1874/birth/f2/child", "anna_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-411/1894/marriage/8/bride", "anna_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m29/mother", "anna_ivanovna_inichkova"),
       mention("r1:Эммануиловка/627-255-503/1901/birth/m15/godmother", "anna_ivanovna_inichkova"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/f1/godmother", "anna_ivanovna_inichkova"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/m7/godmother", "anna_ivanovna_inichkova"),
       mention("r1:Эммануиловка/627-279-65/1914/birth/f23/godmother", "anna_ivanovna_inichkova"))

person("mitrofan_andreevich_inichkov",
       mention("r1:Эммануиловка/627-255-411/1894/marriage/8/groom", "mitrofan_andreevich_inichkov"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m29/father", "mitrofan_andreevich_inichkov"))
