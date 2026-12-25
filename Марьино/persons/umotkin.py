# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Сын Дмитрия Григорьевича и Варвары Фёдоровны Головачёвых, записанных «Умоткиными»: родился
# ai: 17.06.1864 (мужская № 14), погребён 18.07.1864 в 1 месяц.
person("ivan_dmitrievich_umotkin",
       mention("r1:Эммануиловка/627-255-677/1864/birth/m14/child", "ivan_dmitrievich_umotkin"),
       mention("r1:Эммануиловка/627-255-677/1864/death/m13/deceased", "ivan_dmitrievich_umotkin"))
