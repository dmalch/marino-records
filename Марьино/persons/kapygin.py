# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: В сказке 1858 года (двор 34) один во дворе, 58 лет. Погребённый 15.11.1870 (мужская № 16)
# ai: «Яковъ», 70 лет, — возможно, он: возраст сходится, но фамилии в записи нет, а отчество не
# ai: читается.
person("jakov_efremovich_kapygin",
       mention("r1:Марьино/12-1-2117/1858/household/34/member1", "jakov_efremovich_kapygin"),
       mention("r1:Эммануиловка/627-255-190/1870/death/m16/deceased", "jakov"))
