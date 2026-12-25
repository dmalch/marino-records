# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Жених 1870 года (№ 12, 19 лет, первый брак — с Варварой Матвеевой), в 1875 году — снова жених.
# ai: В сказке 1858 года он 1852 года рождения.
person("vasilij_grigorevich_bychkov",
       mention("r1:Марьино/12-1-2117/1858/household/18/member5", "vasilij_grigorevich_bychkov"),
       mention("r1:Эммануиловка/627-255-190/1870/marriage/12/groom", "vasilij_grigorevich_bychkov"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/17/witness4", "vasilij_grigorevich_bychkov"),
       mention("r1:Эммануиловка/627-255-219/1875/marriage/4/groom", "vasilij_grigorevich_bychkov"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/f8/father", "vasilij_grigorevich_bychkov"))

# ai: Флор, он же Фрол: в сказке 1858 года (двор 18) ему 27½ лет, восприемник 1860–1862 годов.
person("flor_grigorevich_bychkov",
       mention("r1:Марьино/12-1-2117/1858/household/18/member4", "flor_grigorevich_bychkov"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m7/godfather", "flor_grigorevich_bychkov"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f26/godfather", "flor_grigorevich_bychkov"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m18/godfather", "flor_grigorevich_bychkov"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f15/godfather", "flor_grigorevich_bychkov"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/4/witness2", "flor_grigorevich_bychkov"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m30/godfather", "flor_grigorevich_bychkov"))

# ai: Хозяин двора 18 в сказке 1858 года, поручитель 1861 года (№ 8).
person("jakov_mamantovich_bychkov",
       mention("r1:Марьино/12-1-2117/1858/household/18/member1", "jakov_mamantovich_bychkov"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/8/witness2", "jakov_mamantovich_bychkov"))
