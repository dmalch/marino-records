# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Сын Фёдора Семёновича (сказка 1858 года, двор 49): родился около 1812 года, к 1858 году
# ai: переведён в Еммануилово. Отец Филиппа (рождение 2.01.1838, мужская № 1; умер в 1850 году) и
# ai: восприемник 1838 года (женская № 20).
person("dmitrij_fedorovich_kazhurin",
       mention("r1:Шаморга/627-255-79/1838/birth/m1/father", "dmitrij_fedorovich_kazhurin"),
       mention("r1:Шаморга/627-255-79/1838/birth/f20/godfather", "dmitrij_fedorovich_kazhurin"),
       mention("r1:Марьино/12-1-2117/1858/household/49/member2", "dmitrij_fedorovich_kazhurin"),
       name=Name(surname="Кажурин"))

person("filipp_dmitrievich_kazhurin",
       mention("r1:Шаморга/627-255-79/1838/birth/m1/child", "filipp_dmitrievich_kazhurin"),
       mention("r1:Марьино/12-1-2117/1858/household/49/member3", "filipp_dmitrievich_kazhurin"),
       name=Name(surname="Кажурин"))
