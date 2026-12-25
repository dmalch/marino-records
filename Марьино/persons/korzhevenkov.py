# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: В записи о рождении 1863 года (женская № 6) она «Иванова» — ошибка писца: муж тот же, Аким
# ai: Пантелеймонович, а во всех остальных записях она Никифоровна.
person("marina_nikiforovna_korzhevenkova",
       mention("r1:Марьино/12-1-2117/1858/household/30/member5", "marina_nikiforovna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f6/mother", "marina_ivanovna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f9/mother", "marina_nikiforovna_karzhevenkova"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/m11/mother", "marina_nikiforovna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f8/mother", "marina_nikiforovna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f13/mother", "marina_nikiforovna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m18/mother", "marina_nikiforovna_korzhevenkova"),
       name=Name(patronymic="Никифоровна", aliases=["Каржевенкова"]))
