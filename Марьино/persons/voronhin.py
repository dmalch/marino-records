# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: В сказке 1858 года (двор 4) — Игнат Яковлев (22½ лет) и жена Дарья Филиппова (19½); они же
# ai: родители Михаила (рождение 1861, мужская № 9).
person("ignatij_jakovlevich_voronhin",
       mention("r1:Марьино/12-1-2117/1858/household/4/member5", "ignatij_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m9/father", "ignatij_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m25/godfather", "ignatij_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m31/godfather", "ignatij_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f5/father", "ignatij_jakovlevich_voronkin"))

# ai: В сказке 1858 года (двор 4) ему 15½ лет. С женой Матроной Борисовной — отец Павла (рождение
# ai: 1863, мужская № 24), Георгия (1865, мужская № 7) и Алексея (1875, мужская № 9). Мать Феодора
# ai: (рождение 1871, мужская № 20, погребён в 1872 году, мужская № 1) записана «Матрона Васильева»:
# ai: вторая жена или ошибка в отчестве, не решено, и она не сведена.
person("filipp_jakovlevich_voronhin",
       mention("r1:Марьино/12-1-2117/1858/household/4/member2", "filipp_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m24/father", "filipp_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m7/father", "filipp_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/m20/father", "filipp_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-201/1872/death/m1/relative1", "filipp_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m9/father", "filipp_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f21/father", "filipp_jakovlevich_voronkin"),
       mention("r1:Эммануиловка/627-255-237/1877/death/f21/relative1", "filipp_jakovlevich_voronkin"))

# ai: Дочь Филиппа Яковлевича и Матроны Борисовны: родилась 13.08.1877 (женская № 21), погребена
# ai: 14.12.1877 (женская № 21) в 4 месяца.
person("evdokija_filippovna_voronkina",
       mention("r1:Эммануиловка/627-255-237/1877/birth/f21/child", "evdokija_filippovna_voronkina"),
       mention("r1:Эммануиловка/627-255-237/1877/death/f21/deceased", "evdokija_filippovna"))
