# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("vasilij_ivanovich_kalatilin",
       mention("r1:Шаморга/627-255-79/1838/birth/m24/child", "vasilij_ivanovich_kalatilin"),
       mention("r1:Марьино/12-1-2117/1858/household/46/member4", "vasilij_ivanovich_kolatilin"),
       name=Name(aliases=["Колатилин"]))

# ai: Отец в рождении Василия (1838, мужская № 24) и глава двора 46 сказки 1858 года — один человек:
# ai: решение владельца, 31.12.2026.
person("ivan_sevastjanovich_kalatilin",
       mention("r1:Шаморга/627-255-79/1838/birth/m24/father", "ivan_sevastjanovich_kalatilin"),
       mention("r1:Марьино/12-1-2117/1858/household/46/member1", "ivan_sevastjanovich_kolatilin"),
       name=Name(aliases=["Колатилин"]))
