# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Восприемник 1863 года (мужская № 32, у Кирпичёвых-Головачёвых) и 1865 года (женская № 2, у
# ai: Калугиных): другого Алексея Васильевича Баранова в книгах нет.
person("aleksej_vasilevich_baranov",
       mention("r1:Эммануиловка/627-255-171/1863/birth/m32/godfather", "aleksej_vasilevich_baranov"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f2/godfather", "aleksej_vasilevich_baranov"))
