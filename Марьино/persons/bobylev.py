# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Жена Дмитрия Степановича: в сказке 1858 года (двор 16) ей 37 лет, погребена 17.12.1863 в 45
# ai: лет, при муже. В метрике фамилия записана «Болылевы».
person("anna_antonovna_bobyleva",
       mention("r1:Марьино/12-1-2117/1858/household/16/member6", "anna_antonovna_bobyleva"),
       mention("r1:Эммануиловка/627-255-171/1863/death/f12/deceased", "anna_antonovna_bolyleva"),
       name=Name(aliases=["Бобылева"]))

person("dmitrij_stepanovich_bobylev",
       mention("r1:Марьино/12-1-2117/1858/household/16/member4", "dmitrij_stepanovich_bobylev"),
       mention("r1:Эммануиловка/627-255-171/1863/death/f12/relative1", "dmitrij_stepanovich_bolylev"),
       name=Name(maiden="Бобылев"))
