# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Восприемница у детей Алексея Акимовича Коржавина и Анны Егоровны, сестра матери: в 1904 году
# ai: она ещё Зрюева, в 1906 и 1908 годах — по мужу; вторые восприемники в 1904 и 1908 годах — их
# ai: братья Антон и Андрей Зрюевы. «Саушкина» — разовое написание фамилии Сауткиных.
person("akilina_egorovna_sautkina",
       mention("r1:Эммануиловка/627-255-542/1904/birth/f25/godmother", "akilina_egorovna_zrjueva"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/m23/godmother", "akilina_egorovna_sautkina"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/f17/godmother", "akilina_egorovna_saushkina"),
       name=Name(surname="Сауткина", maiden="Зрюева", aliases=["Саушкина"]))
