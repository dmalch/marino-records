# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Из Боголюбовки, жених 1900 года (№ 8, 19 лет), восприемник у Захара Назаровича и Екатерины
# ai: Тимофеевны Калугиных в 1900 (мужская № 49) и 1903 (женская № 20) годах. «Иванов Фёдор
# ai: Максимович», восприемник у той же пары в 1897 году (мужская № 28), с ним не сведён.
person("fedor_maksimovich_mahonin",
       mention("r1:Эммануиловка/627-255-487/1900/marriage/8/groom", "fedor_maksimovich_mahonin"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/m49/godfather", "fedor_maksimovich_mahonin"),
       mention("r1:Эммануиловка/627-255-530/1903/birth/f20/godfather", "fedor_maksimovich_mahonin"))
