# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Восприемник 1838 года (мужская № 17) и поручитель жениха 1839 года (№ 13).
person("matvej_ivanovich_bajarinov",
       mention("r1:Шаморга/627-255-79/1838/birth/m17/godfather", "matvej_ivanovich_bajarinov"),
       mention("r1:Шаморга/627-255-83/1839/marriage/13/witness2", "matvej_ivanovich_bajarinov"))
