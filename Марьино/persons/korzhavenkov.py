# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: В записи о рождении (1863, женская № 6) фамилия отца — «Коржевенковъ», при венчании —
# ai: «Коржавенкова».
person("tatjana_iakimovna_korzhavenkova",
       mention("r1:Эммануиловка/627-255-171/1863/birth/f6/child", "tatjana_iakimovna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-272/1881/marriage/6/bride", "tatjana_iakimovna_korzhavenkova"),
       mention("r1:Эммануиловка/627-255-282/1882/birth/f3/mother", "tatjana_iakimovna_cherkasova"),
       mention("r1:Эммануиловка/627-255-305/1884/birth/f24/mother", "tatjana_iakimovna_cherkasova"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f26/mother", "tatjana_iakimovna_cherkasova"),
       mention("r1:Эммануиловка/627-255-425/1895/birth/m15/mother", "tatjana_iakimovna_cherkasova"),
       name=Name(maiden="Коржавенкова", aliases=["Коржевенкова"]))
