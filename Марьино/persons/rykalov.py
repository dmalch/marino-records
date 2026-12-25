# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: В сказке 1858 года (двор 13) ему 34 года; восприемник 1860 (мужская № 6 и 15) и 1862 (женская
# ai: № 6) годов.
person("fedor_dorofeevich_rykalov",
       mention("r1:Марьино/12-1-2117/1858/household/13/member1", "fedor_dorofeevich_rykalov"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m6/godfather", "fedor_dorofeevich_rykalov"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m15/godfather", "fedor_dorofeevich_rykalov"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f6ж/godfather", "fedor_dorofeevich_rykalov"))
