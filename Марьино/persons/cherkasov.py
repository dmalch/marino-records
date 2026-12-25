# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("fedor_vasilevich_cherkasov",
       mention("r1:Эммануиловка/627-279-8/1908/birth/f14/father", "fedor_vasilevich_cherkasov"),
       mention("r1:Эммануиловка/627-279-27/1910/birth/m7/father", "fedor_vasilevich_cherkasov"))

person("matrona_sevastjanovna_cherkasova",
       mention("r1:Эммануиловка/627-279-8/1908/birth/f14/mother", "matrona_sevastjanovna_cherkasova"),
       mention("r1:Эммануиловка/627-279-27/1910/birth/m7/mother", "matrona_sevastjanovna_cherkasova"))

person("vasilij_stepanovich_cherkasov",
       mention("r1:Марьино/12-1-2117/1858/household/7/member4", "vasilij_stepanovich_cherkasov"),
       mention("r1:Эммануиловка/627-255-272/1881/marriage/6/groom", "vasilij_stepanovich_cherkasov"),
       mention("r1:Эммануиловка/627-255-282/1882/birth/f3/father", "vasilij_stepanovich_cherkasov"),
       mention("r1:Эммануиловка/627-255-305/1884/birth/f24/father", "vasilij_stepanovich_cherkasov"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f26/father", "vasilij_stepanovich_cherkasov"),
       mention("r1:Эммануиловка/627-255-425/1895/birth/m15/father", "vasilij_stepanovich_cherkasov"))

# ai: Хозяин двора 7 в сказке 1858 года (37½ лет, жена Пелагея Спиридонова). В 1861 году погребена
# ai: его жена Мелания Филиппова (38 лет), с 1864 года (брак № 11) он женат на Ксении Дмитриевой; их
# ai: дети — Елена (1872, женская № 16) и Дмитрий (1875, мужская № 7).
person("stepan_matveevich_cherkasov",
       mention("r1:Марьино/12-1-2117/1858/household/7/member1", "stepan_matveevich_cherkasov"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m16/godfather", "stepan_matveevich_cherkasov"),
       mention("r1:Эммануиловка/627-255-167/1861/death/f7/relative1", "stepan_matveevich_cherkasov"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/11/groom", "stepan_matveevich_cherkasov"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f16/father", "stepan_matveevich_cherkasov"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m7/father", "stepan_matveevich_cherkasov"))

# ai: Жена Степана Матвеевича (брак 1864 № 11), мать Дмитрия (рождение 1875, мужская № 7).
person("ksenija_dmitrievna_cherkasova",
       mention("r1:Эммануиловка/627-255-677/1864/marriage/11/bride", "ksenija_dmitrievna_kolbukova"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f16/mother", "ksenija_dmitrievna_cherkasova"),
       mention("r1:Эммануиловка/627-255-219/1875/birth/m7/mother", "ksenija_dmitrievna_cherkasova"))

# ai: В сказке 1858 года (двор 7) — Филипп Матвеев (25½ лет) и жена Неонила Алексеева (24½); они же
# ai: — родители Татьяны (рождение 1864, женская № 1). Мать там записана «Неонила Филипова»,
# ai: отчеством по мужу: другой Неонилы Алексеевны в книгах нет.
person("filipp_matveevich_cherkasov",
       mention("r1:Марьино/12-1-2117/1858/household/7/member5", "filipp_matveevich_cherkasov"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f1/father", "filipp_matveevich_cherkasov"))

person("neonilla_alekseevna_cherkasova",
       mention("r1:Марьино/12-1-2117/1858/household/7/member10", "neonilla_alekseevna_cherkasova"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/f1/mother", "neonilla_filippovna_cherkasova"),
       name=Name(patronymic="Алексеевна", aliases=["Филипповна"]))
