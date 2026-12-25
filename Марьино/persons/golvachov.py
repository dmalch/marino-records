# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Сын Григория Ивановича (сказка 1858 года, двор 28, 21½ лет), жених 1861 года (№ 8); невеста —
# ai: Матрона Нестеровна Колина.
person("anton_grigorevich_golovachev",
       mention("r1:Марьино/12-1-2117/1858/household/28/member3", "anton_grigorevich_golvachov"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/8/groom", "anton_grigorevich_golovachev"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f21/godfather", "anton_grigorevich_golovachev"),
       name=Name(aliases=["Голвачов"]))

# ai: Жена Григория Ивановича: в сказке 1858 года (двор 28) ей 58½ лет, погребена 8.02.1876 (женская
# ai: № 3) вдовой в 84 года. Рождение выходит около 1799 и около 1792 года.
person("ekaterina_ivanovna_golovacheva",
       mention("r1:Марьино/12-1-2117/1858/household/28/member5", "ekaterina_ivanovna_golvachova"),
       mention("r1:Эммануиловка/627-255-227/1876/death/f3/deceased", "ekaterina_ivanovna_golovacheva"),
       name=Name(aliases=["Голвачова"]))
