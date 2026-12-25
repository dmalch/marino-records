# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Урождённая Толмачёва, невеста Гавриила Сергеевича Калугина (1875 № 3), мать Евдокии (рождение
# ai: 1876, женская № 9; муж там записан «Гаврилъ Петровъ»). Восприемница 1876 года (мужская № 14),
# ai: «Пелагія Иванова Калугина», пока не сведена.
person("pelageja_ivanovna_kalugina",
       mention("r1:Эммануиловка/627-255-219/1875/marriage/3/bride", "pelageja_ivanovna_tolmacheva"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/f9/mother", "pelageja_ivanovna_kalugina"))
