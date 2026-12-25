# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Диакон «села Мануилова», восприемник 1874 года у Воробьёвых (женская № 16) и у Свищёвых
# ai: (мужская № 16).
person("ivan_vasilevich_smirnov",
       mention("r1:Эммануиловка/627-255-213/1874/birth/f16/godfather", "ivan_vasilevich_smirnov"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m16/godfather", "ivan_vasilevich_smirnov"))
