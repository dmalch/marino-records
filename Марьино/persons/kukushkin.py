# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("ivan_petrovich_kukushkin",
       mention("r1:Эммануиловка/627-255-378/1891/marriage/4/groom", "ivan_petrovich_kukushkin"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f2/father", "ivan_petrovich_kukushkin"),
       mention("r1:Эммануиловка/627-255-396/1893/birth/f31/father", "ivan_petrovich_kukushkin"))

# ai: Поручитель 1838 (№ 8) и 1839 (№ 13) годов. Иван, сын Григория Кузьмича, во дворе 61 сказки
# ai: 1858 года — вероятно, он же, но пока не сведён.
person("ivan_grigorevich_kukushkin",
       mention("r1:Шаморга/627-255-79/1838/marriage/8/witness2", "ivan_grigorevich_kukushkin"),
       mention("r1:Шаморга/627-255-83/1839/marriage/13/witness4", "ivan_grigorevich_kukushkin"))
