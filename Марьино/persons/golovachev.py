# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

person("aleksej_mihajlovich_golovachev",
       mention("r1:Эммануиловка/627-255-213/1874/marriage/9/groom", "aleksej_mihajlovich_golovachev"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m14/father", "aleksej_mihajlovich_golovachev"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m25/godfather", "aleksej_mihajlovich_golovachev"))

person("daniil_dmitrievich_golovachev",
       mention("r1:Эммануиловка/627-255-167/1861/birth/m20/child", "daniil_dmitrievich_golovachev"),
       mention("r1:Эммануиловка/627-255-282/1882/marriage/13/groom", "daniil_dmitrievich_golovachev"),
       mention("r1:Эммануиловка/627-255-425/1895/birth/f24/father", "daniil_dmitrievich_golovachev"),
       mention("r1:Эммануиловка/627-255-503/1901/birth/m9/father", "daniil_dmitrievich_golovachev"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/m11/father", "daniil_dmitrievich_glavachov"),
       name=Name(aliases=["Главачов"]))

person("vassa_efimovna_morozova",
       mention("r1:Эммануиловка/627-255-282/1882/marriage/13/bride", "vassa_efimovna_morozova"),
       mention("r1:Эммануиловка/627-255-425/1895/birth/f24/mother", "vassa_efimovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-503/1901/birth/m9/mother", "vassa_efimovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/m11/mother", "vassa_efimovna_glavachova"),
       name=Name(aliases=["Главачова"]))

# ai: С женой Варварой Фёдоровой — родители Даниила (рождение 1861, мужская № 20), Александры (1872,
# ai: женская № 15) и ребёнка 1875 года (женская № 18); восприемник 1860 года (мужская № 18). С
# ai: Дмитрием двора 28 в сказке 1858 года пока не сведён.
person("dmitrij_grigorevich_golovachev",
       mention("r1:Эммануиловка/627-255-165/1860/birth/m18/godfather", "dmitrij_grigorevich_golovachev"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m20/father", "dmitrij_grigorevich_golovachev"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f25/godfather", "dmitrij_grigorevich_golovachev"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m14/father", "dmitrij_grigorevich_umotkin"),
       mention("r1:Эммануиловка/627-255-677/1864/death/m13/relative1", "dmitrij_umotkin"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f15/father", "dmitrij_grigorevich_golovachev"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/4/witness3", "dmitrij_grigorevich_golovachev"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f18/father", "dmitrij_grigorevich_golovachev"),
       name=Name(aliases=["Умоткин"]))

# ai: Жена Дмитрия Григорьевича, мать Александры (рождение 1872, женская № 15).
person("varvara_fedorovna_golovacheva",
       mention("r1:Эммануиловка/627-255-167/1861/birth/m20/mother", "varvara_fedorovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m14/mother", "varvara_fedorovna_umotkina"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f15/mother", "varvara_fedorovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f18/mother", "varvara_fedorovna_golovacheva"),
       name=Name(aliases=["Умоткина"]))

# ai: Постоялец Василия Ильича Головачёва (сказка 1858 года, двор 25, 17½ лет), жених 1861 года (№
# ai: 1), отец Андрея (рождение 1865, мужская № 23), восприемник 1872 года (женская № 15).
person("daniil_fedorovich_golovachev",
       mention("r1:Марьино/12-1-2117/1858/household/25/member4", "daniil_fedorovich"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/1/groom", "daniil_fedorovich_golovachev"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m3/father", "daniil_fedorovich_golovachev"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m14/godfather", "daniil_fedorovich_golovachev"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m23/father", "daniil_fedorovich_golovachev"),
       mention("r1:Эммануиловка/627-255-195/1871/marriage/1/witness2", "daniil_fedorovich_golovachev"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f8/godfather", "daniil_fedorovich_golovachev"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f15/godfather", "daniil_fedorovich_golovachev"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/9/witness3", "daniil_fedorovich_golovachev"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f15/father", "daniil_fedorovich_golovachev"))

# ai: Зять Василия Ильича Головачёва (сказка 1858 года, двор 25, 30½ лет), жена Агафья Васильева.
# ai: Уличная фамилия Головачёвых — Кирпичёвы: он «Кирпичевъ» как отец Андрея (рождение 1863,
# ai: мужская № 32) и «Головачевъ» как поручитель того же года (№ 6). «Михаилъ Ивановъ Кирпичевъ»
# ai: 1860 года (мужская № 15) — он же: та же жена; отчество расходится со сказкой. В 1865 году (№
# ai: 5) женился вторым браком, вдовцом: Агафья погребена 7.09.1864.
person("mihail_fedorovich_golovachev",
       mention("r1:Марьино/12-1-2117/1858/household/25/member2", "mihail_fedorovich"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m15/father", "mihail_ivanovich_kirpichev"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/6/witness2", "mihail_fedorovich_golovachev"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m32/father", "mihail_fedorovich_kirpichev"),
       mention("r1:Эммануиловка/627-255-677/1864/death/f15/relative1", "mihail_golovachev"),
       mention("r1:Эммануиловка/627-255-173/1865/marriage/5/groom", "mihail_fedorovich_golovachev"),
       name=Name(patronymic="Федорович", aliases=["Головачев", "Иванович"]))

# ai: Жена Михаила Фёдоровича (сказка 1858 года, двор 25, 28½ лет), мать Андрея (рождение 1863,
# ai: мужская № 32).
person("agafja_vasilevna_golovacheva",
       mention("r1:Марьино/12-1-2117/1858/household/25/member5", "agafja_vasilevna"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m15/mother", "agafja_vasilevna_kirpicheva"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m32/mother", "agafja_vasilevna_kirpicheva"),
       mention("r1:Эммануиловка/627-255-677/1864/death/f15/deceased", "agafja_vasilevna_golovacheva"),
       name=Name(maiden="Головачева"))

# ai: Невеста Даниила Фёдоровича Головачёва (1861 № 1), мать Григория (рождение 1864, мужская № 3,
# ai: там она «Акилина Яковлева»), Андрея (1865, мужская № 23) и Марьи (1875, женская № 15).
# ai: Восприемница у Головачёвых в 1871 году (мужская № 4): фамилия там обрезана у корешка.
person("akilina_filippovna_golovacheva",
       mention("r1:Эммануиловка/627-255-167/1861/marriage/1/bride", "akilina_filippovna_kazejkina"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f6/godmother", "akilina_filippovna_kirpicheva"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m3/mother", "akilina_jakovlevna_golovacheva"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f9/godmother", "akilina_filippovna_kirpicheva"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m23/mother", "akilina_filippovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/m4/godmother", "akilina_filippovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/f14/godmother", "akilina_filippovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f15/mother", "akilina_filippovna_golovacheva"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m25/godmother", "akilina_filippovna_golovacheva"),
       name=Name(surname="Головачева", aliases=["Яковлевна", "Кирпичева"]))

# ai: Родился 19.01.1864 (мужская № 3), жених 1882 года (№ 4, «18 лет»), поручитель 1887 года (№ 8).
# ai: Жена — Феодосия Васильевна Моисеева.
person("grigorij_daniilovich_golovachev",
       mention("r1:Эммануиловка/627-255-677/1864/birth/m3/child", "grigorij_daniilovich_golovachev"),
       mention("r1:Эммануиловка/627-255-282/1882/marriage/4/groom", "grigorij_daniilovich_golovachev"),
       mention("r1:Эммануиловка/627-255-338/1887/marriage/8/witness3", "grigorij_daniilovich_golovachev"))

# ai: Дочь Василия Феофилактовича и Анисьи Спиридоновны Моисеевых, родилась 25.05.1864 (женская №
# ai: 21); невеста 1882 года (№ 4) — «Ѳеодосія Моисеева, 18». Позже она «Ѳеодосія Васильева
# ai: Головачева», в 1887 году вдова: её муж Григорий погребён в августе того года (мужская № 7) в
# ai: 24 года.
person("feodosija_vasilevna_golovacheva",
       mention("r1:Эммануиловка/627-255-677/1864/birth/f21/child", "feodosija_vasilevna_moiseeva"),
       mention("r1:Эммануиловка/627-255-282/1882/marriage/4/bride", "feodosija_moiseevna"),
       mention("r1:Эммануиловка/627-255-292/1883/birth/f17/godmother", "feodosija_vasilevna_golovacheva"),
       mention("r1:Эммануиловка/627-255-327/1886/birth/f17/godmother", "feodosija_vasilevna_golovacheva"),
       mention("r1:Эммануиловка/627-255-338/1887/birth/m33/mother", "feodosija_vasilevna_golovacheva"),
       reject=[Reject(Name(patronymic="Моисеевна"))])

# ai: Глава двора 57 в сказке 1858 года (61 год в 1850-м). В 1839 году он «Кирпичевъ», поручитель
# ai: жениха (№ 10); его зять Максим Ефимович тоже записан «Кирпичевъ». Кирпичёвы — уличная фамилия
# ai: Головачёвых.
person("pavel_stepanovich_golovachov",
       mention("r1:Марьино/12-1-2117/1858/household/57/member1", "pavel_stepanovich_golovachov"),
       mention("r1:Шаморга/627-255-83/1839/marriage/10/witness1", "pavel_stepanovich_kirpichev"),
       name=Name(surname="Головачов", aliases=["Кирпичев"]))
