# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

person("agrippina_egorovna_mazaeva",
       mention("r1:Эммануиловка/627-255-327/1886/marriage/5/bride", "agrippina_egorovna_mazaeva"),
       mention("r1:Эммануиловка/627-255-368/1890/birth/m26/mother", "agrippina_egorovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-396/1893/birth/f11/mother", "agrippina_egorovna_moiseeva"))

# ai: Дочь Акима Пантелеймоновича, родилась в марте 1875 года; невесте 1894 года, «Дарья Акимова
# ai: Каржавина», 19 лет. В записях 1890 и 1892 годов она восприемница под девичьей фамилией,
# ai: замужем — Моисеева.
person("darja_iakimovna_korzhavina",
       mention("r1:Эммануиловка/627-255-219/1875/birth/f13/child", "darja_iakimovna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-368/1890/birth/m10/godmother", "darja_iakimovna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f24/godmother", "darja_iakimovna_karzhavina"),
       mention("r1:Эммануиловка/627-255-411/1894/marriage/15/bride", "darja_iakimovna_karzhavina"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/f10/mother", "darja_iakimovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-461/1898/birth/m31/mother", "darja_iakimovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/f38/godmother", "darja_iakimovna_moiseeva"),
       name=Name(surname="Моисеева", aliases=["Каржавина"]),
       reject=[Reject(Name(surname="Коржевенкова"))])

person("fedor_vasilevich_moiseev",
       mention("r1:Эммануиловка/627-255-282/1882/birth/f16/godfather", "fedor_vasilevich_moiseev"),
       mention("r1:Эммануиловка/627-255-327/1886/marriage/5/groom", "fedor_vasilevich_moiseev"),
       mention("r1:Эммануиловка/627-255-359/1889/birth/m8/godfather", "fedor_vasilevich_moiseev"),
       mention("r1:Эммануиловка/627-255-368/1890/birth/m26/father", "fedor_vasilevich_moiseev"),
       mention("r1:Эммануиловка/627-255-396/1893/birth/f11/father", "fedor_vasilevich_moiseev"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/m26/godfather", "fedor_vasilevich_moiseev"))

person("feodosija_pavlovna_moiseeva",
       mention("r1:Эммануиловка/627-279-37/1911/birth/m1/mother", "feodosija_pavlovna_moiseeva"),
       mention("r1:Эммануиловка/627-279-47/1912/birth/m31/mother", "feodosija_pavlovna_moiseeva"))

# ai: Женат дважды: на Дарье Акимовне Коржавиной и с 1906 года (брак № 4) на Феодосии Павловне. Это
# ai: один человек: его сестра Степанида — восприемница детей от обоих браков (1896, женская № 10;
# ai: 1911, мужская № 1).
person("grigorij_petrovich_moiseev",
       mention("r1:Эммануиловка/627-255-411/1894/marriage/15/groom", "grigorij_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/f10/father", "grigorij_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-461/1898/birth/m31/father", "grigorij_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-530/1903/birth/m6/godfather", "grigorij_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-578/1907/birth/m6/godfather", "grigorij_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-279-37/1911/birth/m1/father", "grigorij_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-279-47/1912/birth/m31/father", "grigorij_petrovich_moiseev"))

# ai: Сын Петра Степановича, единственного Петра Моисеева в книгах; родился 9.01.1870 (мужская № 5),
# ai: жених 1888 года (№ 5, 18 лет), погребён в 1914 году (мужская № 1, 45 лет). Отец ребёнка 1909
# ai: года (женская № 29) — он же: жена там Степанида Тимофеева, как и при венчании 1888 года (№ 5).
# ai: В записи 1913 года (женская № 5) фамилия читается наполовину.
person("ivan_petrovich_moiseev",
       mention("r1:Эммануиловка/627-255-190/1870/birth/m5/child", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-350/1888/marriage/5/groom", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-359/1889/birth/f32/father", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/f2/father", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-396/1893/birth/f9/father", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m31/father", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-436/1896/marriage/4/witness3", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/m9/father", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/f29/father", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/f3/father", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/f14/father", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/f31/father", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-279-17/1909/birth/f29/father", "ivan_petrovich_moiseev"),
       mention("r1:Эммануиловка/627-279-56/1913/birth/f5/godfather", "ivan_petrovich_ev"),
       reject=[Reject(Name(surname="?ев"))])

# ai: Жена Ивана Петровича Моисеева, урождённая Стефанида Тимофеевна Колина из Желанного (брак 1888
# ai: № 5, 17 лет). Тимофеевой она названа и в рождениях 1891–1894 и 1902–1909 годов; «Николаева»
# ai: (1889, женская № 32), «Матвеева» (1897, мужская № 9) и «Михайлова» (1899, женская № 29),
# ai: по-видимому, ошибки писца: муж везде тот же.
person("stepanida_timofeevna_moiseeva",
       mention("r1:Эммануиловка/627-255-350/1888/marriage/5/bride", "stepanida_timofeevna_kolina"),
       mention("r1:Эммануиловка/627-255-359/1889/birth/f32/mother", "stepanida_nikolaevna_moiseeva"),
       mention("r1:Эммануиловка/627-255-378/1891/birth/f2/mother", "stepanida_timofeevna_moiseeva"),
       mention("r1:Эммануиловка/627-255-396/1893/birth/f9/mother", "stepanida_timofeevna_moiseeva"),
       mention("r1:Эммануиловка/627-255-411/1894/birth/m31/mother", "stepanida_timofeevna_moiseeva"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/m9/mother", "stepanida_matveevna_moiseeva"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/f29/mother", "stepanida_mihajlovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/f3/mother", "stepanida_timofeevna_moiseeva"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/f14/mother", "stepanida_timofeevna_moiseeva"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/f31/mother", "stepanida_timofeevna_moiseeva"),
       mention("r1:Эммануиловка/627-279-17/1909/birth/f29/mother", "stepanida_timofeevna_moiseeva"),
       name=Name(patronymic="Тимофеевна", aliases=["Матвеевна", "Михайловна"]))

# ai: В сказке 1858 года (двор 10) — «Василій Филатовъ» (33 года) и жена Анисья Спиридонова (32);
# ai: они же родители Дарьи (рождение 1860, женская № 11). Поручитель 1876 года (№ 5): другого
# ai: Василия Феофилактовича в книгах нет.
person("vasilij_feofilaktovich_moiseev",
       mention("r1:Марьино/12-1-2117/1858/household/10/member3", "vasilij_feofilaktovich_moiseev"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f11/father", "vasilij_feofilaktovich"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f21/father", "vasilij_filippovich_moiseev"),
       mention("r1:Эммануиловка/627-255-227/1876/marriage/5/witness2", "vasilij_feofilaktovich_moiseev"),
       mention("r1:Эммануиловка/627-255-237/1877/marriage/7/witness1", "vasilij_feofilaktovich_moiseev"),
       name=Name(aliases=["Филиппович"]))

person("anisja_spiridonovna_moiseeva",
       mention("r1:Марьино/12-1-2117/1858/household/10/member9", "anisja_spiridonovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f11/mother", "anisja_spiridonovna"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f21/mother", "anisja_spiridonovna_moiseeva"))

# ai: Брат Василия, хозяин двора 10 в сказке 1858 года (37 лет), жена Степанида Федотова (38½); они
# ai: же родители Василия (рождение 1861, мужская № 7).
person("stepan_feofilaktovich_moiseev",
       mention("r1:Марьино/12-1-2117/1858/household/10/member1", "stepan_feofilaktovich_moiseev"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m7/father", "stepan_feofilaktovich_moiseev"))

person("stepanida_fedotovna_moiseeva",
       mention("r1:Марьино/12-1-2117/1858/household/10/member6", "stepanida_fedotovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-167/1861/birth/m7/mother", "stepanida_fedotovna_moiseeva"))

# ai: Дочь Михаила Ефимовича Воробьёва (сказка 1858 года, двор 24, 9½ лет), жена Петра Степановича
# ai: Моисеева. Отождествлена по имени, возрасту и брату: Василий Михайлович Воробьёв — восприемник
# ai: её ребёнка в 1870 году (мужская № 5). Мать Анны (1871, женская № 28) и Василия (1876, мужская
# ai: № 5), в 1872 году (мужская № 13) восприемница сына того же брата.
person("agafja_mihajlovna_moiseeva",
       mention("r1:Марьино/12-1-2117/1858/household/24/member7", "agafja_mihajlovna"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/m5/mother", "agafja_mihajlovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/f28/mother", "agafja_mihajlovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m13/godmother", "agafja_mihajlovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m5/mother", "agafja_mihajlovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f26/mother", "agafja_mihajlovna_moiseeva"))

# ai: В сказке 1858 года (двор 10) ей 6 лет; восприемница 1870 года (мужская № 5) у брата Петра.
# ai: Фамилия в книге у надрыва, видна только буква «М».
person("darja_stepanovna_moiseeva",
       mention("r1:Марьино/12-1-2117/1858/household/10/member7", "darja_stepanovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/m5/godmother", "darja_stepanovna"))

# ai: В сказке 1858 года (двор 10) ему 11 лет. Отец Ивана (рождение 1870, мужская № 5), Анны (1871,
# ai: женская № 28) и Василия (1876, мужская № 5) с женой Агафьей Михайловной; восприемник 1872
# ai: (мужская № 10) и 1876 (мужская № 7) годов, поручитель 1875 года (№ 3). Другого Петра Моисеева
# ai: в книгах нет.
person("petr_stepanovich_moiseev",
       mention("r1:Марьино/12-1-2117/1858/household/10/member2", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/m5/father", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/f28/father", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m10/godfather", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-213/1874/marriage/10/witness3", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-219/1875/marriage/3/witness4", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m5/father", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m7/godfather", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-282/1882/marriage/4/witness3", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-327/1886/marriage/5/witness1", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-327/1886/marriage/9/witness1", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-368/1890/marriage/5/witness1", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-279-17/1909/birth/f21/godfather", "petr_stepanovich_moiseev"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/f26/father", "petr_stepanovich_moiseev"))

# ai: Дочь Степана Феофилактовича: в сказке 1858 года (двор 10) ей 2 года; восприемница 1874
# ai: (мужская № 13) и 1876 (мужская № 7) годов, «крестьянская девица».
person("feodosija_stepanovna_moiseeva",
       mention("r1:Марьино/12-1-2117/1858/household/10/member8", "feodosija_stepanovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m13/godmother", "feodosija_stepanovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f29/godmother", "feodosija_stepanovna_moiseeva"),
       mention("r1:Эммануиловка/627-255-227/1876/birth/m7/godmother", "feodosija_stepanovna_moiseeva"))
