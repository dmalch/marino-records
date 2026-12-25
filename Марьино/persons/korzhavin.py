# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

# ai: Отец Акима. В сказке 1858 года (двор 30) ему 56 лет, умер в 1888 году (мужская № 7) «от
# ai: дряхлости» в 85 лет: рождение выходит около 1802–1803 годов. Восприемник 1875 года (женская №
# ai: 18), «? Пантелеймоновъ Коржавенковъ», с ним не сведён: Пантелеймонов там отчество, значит это
# ai: один из его сыновей.
person("panteleimon_nikiforovich_korzhavenkov",
       mention("r1:Марьино/12-1-2117/1858/household/30/member1", "panteleimon_nikiforovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-219/1875/death/f4/relative1", "panteleimon_nikiforovich_korzhavenkov"),
       mention("r1:Эммануиловка/627-255-350/1888/death/m7/deceased", "panteleimon_korzhavin"),
       name=Name(surname="Коржавин", aliases=["Коржавенков", "Коржевенков"]))

# ai: Жена Пантелеймона Никифоровича. В сказке 1858 года (двор 30) ей 56½ лет, умерла 2.01.1875
# ai: (женская № 4) «от дряхлости» в 73 года; муж в обеих записях один и тот же. Отчество в записи о
# ai: смерти читается неуверенно.
person("darja_nikitichna_korzhavina",
       mention("r1:Марьино/12-1-2117/1858/household/30/member3", "darja_nikitichna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-219/1875/death/f4/deceased", "darja_nikitina_korzhavenkova"),
       name=Name(surname="Коржавина", aliases=["Коржевенкова", "Коржавенкова"]),
       reject=[Reject(Name(patronymic="Никитина?"))])

# ai: Сестра Акима Пантелеймоновича.
person("glikerija_panteleimonovna_korzhavina",
       mention("r1:Эммануиловка/627-255-237/1877/birth/f3/godmother", "glikerija_panteleimonovna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-461/1898/death/f5/deceased", "glikerija_panteleimonovna_korzhavina"),
       name=Name(surname="Коржавина", aliases=["Коржевенкова"]))

# ai: Восприемница у Головачёвых записана «Каржавина», как и её муж в 1892 и 1896 годах.
person("aleksandra_mihajlovna_kozeeva",
       mention("r1:Эммануиловка/627-255-244/1878/marriage/12/bride", "aleksandra_mihajlovna_kozeeva"),
       mention("r1:Эммануиловка/627-255-368/1890/birth/m10/mother", "aleksandra_mihajlovna_korzhevenkova"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f24/mother", "aleksandra_mihajlovna_karzhavina"),
       mention("r1:Эммануиловка/627-255-425/1895/birth/f24/godmother", "aleksandra_mihajlovna_karzhavina"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/f6/mother", "aleksandra_mihajlovna_karzhavina"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/f38/mother", "aleksandra_mihajlovna_korzhavina"),
       mention("r1:Эммануиловка/627-255-503/1901/birth/m9/godmother", "aleksandra_mihajlovna_korzhavina"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/m11/godmother", "aleksandra_mihajlovna_korzhavina"),
       name=Name(surname="Коржавина", aliases=["Коржевенкова", "Каржавина"]))

person("aleksej__korzhevenkov",
       mention("r1:Эммануиловка/627-255-237/1877/birth/m18/child", "aleksej_iakimovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-436/1896/marriage/7/groom", "aleksej_iakimovich_karzhavin"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/f10/godfather", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/m21/father", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-255-461/1898/death/m19/relative1", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-255-461/1898/birth/m31/godfather", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/m12/father", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/m50/father", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-255-503/1901/marriage/4/witness2", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/m20/father", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/f25/father", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/m23/father", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/f17/father", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-279-27/1910/birth/f1/father", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-279-27/1910/birth/m7/godfather", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-279-37/1911/death/f1/relative1", "aleksej_iakimovich_korzhavin"),
       mention("r1:Эммануиловка/627-279-37/1911/marriage/1/groom", "aleksej_iakimovich_korzhavin"),
       name=Name(surname="Коржавин", aliases=["Коржевенков", "Каржавин"]))

person("anna_egorovna_zrjueva",
       mention("r1:Эммануиловка/627-255-436/1896/marriage/7/bride", "anna_egorovna_zrjueva"),
       mention("r1:Эммануиловка/627-255-452/1897/birth/m21/mother", "anna_egorovna_korzhavina"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/m12/mother", "anna_egorovna_korzhavina"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/m50/mother", "anna_georgievna_korzhavina"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/m20/mother", "anna_georgievna_korzhavina"),
       mention("r1:Эммануиловка/627-255-542/1904/birth/f25/mother", "anna_egorovna_korzhavina"),
       mention("r1:Эммануиловка/627-255-563/1906/birth/m23/mother", "anna_egorovna_korzhavina"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/f17/mother", "anna_egorovna_korzhavina"),
       mention("r1:Эммануиловка/627-279-27/1910/birth/f1/mother", "anna_egorovna_korzhavina"),
       mention("r1:Эммануиловка/627-279-37/1911/death/f1/deceased", "anna_egorovna_korzhavina"),
       name=Name(aliases=["Каржавина"]),
       reject=[Reject(Name(patronymic="Георгиевна"))])

person("dmitrij_iakimovich_korzhevenkov",
       mention("r1:Эммануиловка/627-255-244/1878/marriage/12/groom", "dmitrij_iakimovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-282/1882/birth/f3/godfather", "dmitrij_iakimovich_korzhavenkov"),
       mention("r1:Эммануиловка/627-255-368/1890/birth/m10/father", "dmitrij_iakimovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/m14/godfather", "dmitrij_iakimovich_karzhavin"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f24/father", "dmitrij_iakimovich_karzhavin"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f26/godfather", "dmitrij_iakimovich_karzhavin"),
       mention("r1:Эммануиловка/627-255-425/1895/birth/m15/godfather", "dmitrij_iakimovich_karzhavin"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/f6/father", "dmitrij_iakimovich_karzhavin"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/f38/father", "dmitrij_iakimovich_korzhavin"),
       name=Name(surname="Коржавин", aliases=["Коржевенков", "Каржавин"]))

person("iakim_panteleimonovich_korzhevenkov",
       mention("r1:Марьино/12-1-2117/1858/household/30/member2", "iakim_panteleimonovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f6/father", "iakim_panteleimonovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/f9/father", "iakim_panteleimonovich_karzhevenkov"),
       mention("r1:Эммануиловка/627-255-190/1870/birth/m11/father", "iakim_panteleimonovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f8/father", "iakim_panteleimonovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/f13/father", "iakim_panteleimonovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-237/1877/birth/m18/father", "iakim_panteleimonovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-244/1878/birth/f27/godfather", "iakim_panteleimonovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-255-327/1886/marriage/9/witness4", "iakim_panteleimonovich_korzhevenkov"),
       mention("r1:Эммануиловка/627-279-17/1909/death/m12/deceased", "iakim_panteleimonovich_korzhavin"),
       name=Name(surname="Коржавин", aliases=["Коржевенков", "Каржевенков", "Пантелеимович"]))

person("matrona_dmitrievna_korzhavina",
       mention("r1:Эммануиловка/627-255-388/1892/birth/f24/child", "matrona_dmitrievna_karzhavina"),
       mention("r1:Эммануиловка/627-279-37/1911/marriage/8/bride", "matrona_dmitrievna_korzhavina"),
       mention("r1:Эммануиловка/627-279-74/1915/birth/m5/mother", "matrona_dmitrievna_zrjueva"),
       name=Name(maiden="Коржавина", aliases=["Каржавина"]))

person("ivan_alekseevich_korzhavin",
       mention("r1:Эммануиловка/627-255-452/1897/birth/m21/child", "ivan_alekseevich_korzhavin"),
       mention("r1:Эммануиловка/627-255-461/1898/death/m19/deceased", "ivan_alekseevich_korzhavin"))

# ai: Карточка «Памяти народа» — о нём же: другого человека с этим именем и отцом в книгах нет, год
# ai: рождения сходится с точностью до года, записи о ранней смерти нет.
person("vasilij_alekseevich_korzhavin",
       mention("r1:Эммануиловка/627-255-476/1899/birth/m12/child", "vasilij_alekseevich_korzhavin"),
       mention("r1:Марьино/card/wwii/person-hero101122104~b/person", "vasilij_alekseevich_korzhavin"),
       mention("r1:Марьино/card/wwii/person-hero101122104/person", "vasilij_alekseevich_korzhavin"))

person("mihail_alekseevich_korzhavin",
       mention("r1:Эммануиловка/627-255-487/1900/birth/m50/child", "mihail_alekseevich_korzhavin"),
       mention("r1:Марьино/card/wwii/memorial-chelovek_vpp1992178347~b/person", "mihail_alekseevich_korzhavin"),
       mention("r1:Марьино/card/wwii/memorial-chelovek_vpp1992178347/person", "mihail_alekseevich_korzhavin"))
