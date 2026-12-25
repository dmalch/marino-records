# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Сын Павла Никитича (сказка 1858 года, двор 55, переведён в Еммануилово), поручитель 1863 года
# ai: (№ 6) «изъ Мануилова».
person("aleksandr_pavlovich_kazekin",
       mention("r1:Марьино/12-1-2117/1858/household/55/member2", "aleksandr_pavlovich_kazekin"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/6/witness4", "aleksandr_pavlovich_kazekin"))
