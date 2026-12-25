# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Из Мануилова, венчан 27.04.1875 (№ 12) в 17 лет с Ксенией Степановной Усадиной (18 лет). Их
# ai: дочь Татьяна родилась 13.01.1878 (женская № 5); восприемница — Варвара Степановна Усадина,
# ai: вероятно, сестра матери.
person("stepan_petrovich_kuznetsov",
       mention("r1:Эммануиловка/627-255-219/1875/marriage/12/groom", "stepan_petrovich_kuznetsov"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/f5/father", "stepan_petrovich_kuznetsov"))

person("ksenija_stepanovna_kuznetsova",
       mention("r1:Эммануиловка/627-255-219/1875/marriage/12/bride", "ksenija_stepanovna_usadina"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/f5/mother", "ksenija_stepanovna_kuznetsova"))
