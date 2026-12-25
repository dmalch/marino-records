# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Невеста 30.08.1861 (№ 8), через год — восприемница (1862, женская № 15), «крестьянская жена».
person("matrona_nestorovna_golovacheva",
       mention("r1:Эммануиловка/627-255-167/1861/marriage/8/bride", "matrona_nestorovna_kolina"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f15/godmother", "matrona_nestorovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m14/godmother", "matrona_nestorovna_umotkina"),
       name=Name(aliases=["Умоткина"]))
