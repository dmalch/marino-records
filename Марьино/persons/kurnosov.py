# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Восприемник 4.04.1838 (мужская № 24) и поручитель по невесте 10.04.1838 (№ 8): между записями
# ai: шесть дней, село одно. Деревня не названа, поэтому тёзку исключить нельзя.
person("mihail_ivanovich_kurnosov",
       mention("r1:Шаморга/627-255-79/1838/birth/m24/godfather", "mihail_ivanovich_kurnosov"),
       mention("r1:Шаморга/627-255-79/1838/marriage/8/witness3", "mihail_ivanovich_kurnosov"),
       name=Name(surname="Курносов"))
