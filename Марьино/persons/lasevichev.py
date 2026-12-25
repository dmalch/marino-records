# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: В сказке 1858 года (двор 5) — «Ласеичевъ», поручитель 1863 года (№ 4) — «Ласевичевъ».
person("aleksej_efimovich_lasevichev",
       mention("r1:Марьино/12-1-2117/1858/household/5/member3", "aleksej_efimovich_laseichev"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/4/witness1", "aleksej_efimovich_lasevichev"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/11/witness3", "aleksej_efimovich_lasevichev"),
       name=Name(aliases=["Ласеичев"]))
