# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("evdokija_andreevna_miljutina",
       mention("r1:Эммануиловка/627-255-452/1897/birth/m11/mother", "evdokija_andreevna_miljutina"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/m12/mother", "evdokija_andreevna_miljutina"))

person("mihail_andreevich_miljutin",
       mention("r1:Эммануиловка/627-255-452/1897/birth/m11/father", "mihail_andreevich_miljutin"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/m12/father", "mihail_andreevich_miljutin"))
