# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("jakov_fedotovich_oskin",
       mention("r1:Эммануиловка/627-255-396/1893/marriage/4/groom", "jakov_fedotovich_oskin"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/f14/father", "jakov_fedotovich_oskin"),
       mention("r1:Эммануиловка/627-255-578/1907/birth/m20/father", "jakov_fedotovich_oskin"))

person("marija_daniilovna_golovacheva",
       mention("r1:Эммануиловка/627-255-396/1893/marriage/4/bride", "marija_daniilovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/f14/mother", "marija_daniilovna_oskina"),
       mention("r1:Эммануиловка/627-255-578/1907/birth/m20/mother", "marija_daniilovna_oskina"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f15/child", "marija_daniilovna_golovacheva"))
