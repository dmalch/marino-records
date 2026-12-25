# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Сын билетного солдата Степана Дмитриева и Татьяны Марковой: крещён 22.05.1862 (мужская № 11),
# ai: погребён 8.08.1862 в 4 месяца (мужская № 11), при погребении названа мать.
person("fedor_stepanovich",
       mention("r1:Эммануиловка/627-255-169/1862/birth/m11/child", "fedor_stepanovich"),
       mention("r1:Эммануиловка/627-255-169/1862/death/m11/deceased", "fedor"))

# ai: Мать Феодора: при крещении — «законная жена солдата», при погребении — «солдатка».
person("tatjana_markovna",
       mention("r1:Эммануиловка/627-255-169/1862/birth/m11/mother", "tatjana_markovna"),
       mention("r1:Эммануиловка/627-255-169/1862/death/m11/relative1", "tatjana_markovna"))

# ai: Племянник Ивана Ивановича Усадина: в сказке 1858 года (двор 21) отдан в рекруты в 1855 году, в
# ai: 1862 году — «билетный солдатъ Суворовскаго полка».
person("stepan_dmitrievich",
       mention("r1:Марьино/12-1-2117/1858/household/21/member2", "stepan_dmitrievich"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m11/father", "stepan_dmitrievich"))

# ai: Брат Петра Спиридоновича Епишкина (сказка 1858 года, двор 52); восприемник 1860 года (женская
# ai: № 11) у Анисьи Спиридоновой, вероятно, сестры.
person("efrem_spiridonovich",
       mention("r1:Марьино/12-1-2117/1858/household/52/member7", "efrem_spiridonovich"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f11/godfather", "efrem_spiridonovich"))
