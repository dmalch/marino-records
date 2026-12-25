# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: В сказке 1858 года ему 36½ лет; поручитель жениха в 1870 (№ 6 и 12) и 1876 (№ 7 и 15) годах.
person("ivan_sergeevich_morin",
       mention("r1:Марьино/12-1-2117/1858/household/31/member1", "ivan_sergeevich_morin"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f17/godfather", "ivan_sergeevich_morin"),
       mention("r1:Эммануиловка/627-255-190/1870/marriage/6/witness1", "ivan_sergeevich_morin"),
       mention("r1:Эммануиловка/627-255-190/1870/marriage/12/witness2", "ivan_sergeevich_morin"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/4/witness4", "ivan_sergeevich_morin"),
       mention("r1:Эммануиловка/627-255-227/1876/marriage/7/witness1", "ivan_sergeevich_morin"),
       mention("r1:Эммануиловка/627-255-227/1876/marriage/15/witness1", "ivan_sergeevich_morin"))

# ai: Глава двора 69 в сказке 1858 года (40 лет в 1850-м), поручитель невесты 1839 года (№ 13).
person("jakov_matveevich_morin",
       mention("r1:Марьино/12-1-2117/1858/household/69/member1", "jakov_matveevich_morin"),
       mention("r1:Шаморга/627-255-83/1839/marriage/13/witness3", "jakov_matveevich_morin"))

# ai: Брат Якова (сказка 1858 года, двор 69; 37½ лет в 1850-м), отец Якова, погребённого 3.08.1839 в
# ai: 5 месяцев (мужская № 11).
person("fedor_matveevich_morin",
       mention("r1:Марьино/12-1-2117/1858/household/69/member3", "fedor_matveevich"),
       mention("r1:Шаморга/627-255-83/1839/death/m11/relative1", "fedor_matveevich_morin"))
