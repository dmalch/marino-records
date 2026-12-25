# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: В сказке 1858 года (двор 24, 61½ лет) — «Воробѣйкинъ», поручитель 1861 года (№ 10) —
# ai: «Воробьевъ»; его зять Михаил Ефимович в метриках тоже Воробьёв.
person("fedor_fedorovich_vorobejkin",
       mention("r1:Марьино/12-1-2117/1858/household/24/member1", "fedor_fedorovich_vorobejkin"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/10/witness1", "fedor_fedorovich_vorobev"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/2/witness3", "fedor_fedorovich_vorobev"),
       name=Name(maiden="Воробейкин"))
