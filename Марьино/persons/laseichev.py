# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Жена Алексея Ефимовича (сказка 1858 года, двор 5, 32½ лет, «Ласеичева»), восприемница 1864
# ai: года (женская № 1) — «Ласевичева».
person("matrona_matveevna_lasevicheva",
       mention("r1:Марьино/12-1-2117/1858/household/5/member8", "matrona_matveevna_laseicheva"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f1/godmother", "matrona_matveevna_lasevicheva"),
       name=Name(aliases=["Ласеичева"]))
