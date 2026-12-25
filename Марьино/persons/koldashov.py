# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Сын Ильи Денисовича (сказка 1858 года, двор 43, переведён в Еммануилово), поручитель 1863 года
# ai: (№ 1 и 6) «изъ Мануилова»; фамилия записана «Колдешковъ» и «Колдашовъ».
person("pavel_ilich_koldashov",
       mention("r1:Марьино/12-1-2117/1858/household/43/member2", "pavel_ilich_koldashov"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/6/witness3", "pavel_ilich_koldashov"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/1/witness3", "pavel_ilich_koldeshkov"),
       name=Name(surname="Колдашов", aliases=["Колдешков"]))

# ai: Родился 18.04.1838 (мужская № 26), умер 5.08.1838 в 4 месяца (мужская № 14): отец тот же,
# ai: возраст сходится с днём рождения.
person("fedor_ilich_kaldashev",
       mention("r1:Шаморга/627-255-79/1838/birth/m26/child", "fedor_ilich_kaldashev"),
       mention("r1:Шаморга/627-255-79/1838/death/m14/deceased", "fedor_ilich_kaldashev"),
       name=Name(surname="Калдашев"))

# ai: Отец Феодора, родившегося и умершего в 1838 году, в обеих записях.
person("ilja_denisovich_kaldashev",
       mention("r1:Шаморга/627-255-79/1838/birth/m26/father", "ilja_denisovich_kaldashev"),
       mention("r1:Шаморга/627-255-79/1838/death/m14/relative1", "ilja_denisovich_kaldashev"),
       name=Name(surname="Калдашев"))
