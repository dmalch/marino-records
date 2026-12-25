# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: В сказке 1858 года (двор 67) — Борсуков, поручитель 1861 года (№ 10) — «Барсуковъ».
person("ivan_klimentovich_borsukov",
       mention("r1:Марьино/12-1-2117/1858/household/67/member1", "ivan_klimentovich_borsukov"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/10/witness3", "ivan_klimentovich_barsukov"),
       name=Name(maiden="Борсуков"))
