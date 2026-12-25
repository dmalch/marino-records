# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("ivan_stepanovich_muravev",
       mention("r1:Эммануиловка/627-255-305/1884/marriage/6/groom", "ivan_stepanovich"),
       mention("r1:Эммануиловка/627-255-327/1886/birth/m24/father", "ivan_stepanovich_muravev"))
