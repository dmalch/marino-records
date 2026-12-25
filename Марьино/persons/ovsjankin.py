# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Аксинья, дочь Ивана Прокофьевича Овсянкина от второй жены: в сказке 1858 года (двор 8) ей 2
# ai: месяца; восприемница у сестры Матроны Мазаевой в 1876 году (мужская № 13), «крестьянская дочь
# ai: девица».
person("ksenija_ivanovna_ovsjankina",
       mention("r1:Марьино/12-1-2117/1858/household/8/member7", "ksenija_ivanovna_ovsjankina"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m13/godmother", "ksenija_ivanovna_ovsjankina"))
