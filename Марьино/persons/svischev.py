# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("irina_nikolaevna_svischeva",
       mention("r1:Эммануиловка/627-255-260/1880/birth/m5/mother", "irina_nikolaevna_svischeva"),
       mention("r1:Эммануиловка/627-255-350/1888/birth/f15/mother", "irina_nikolaevna_svischeva"),
       mention("r1:Эммануиловка/627-255-359/1889/birth/m31/mother", "irina_nikolaevna_svischeva"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f27/mother", "irina_nikolaevna_svischeva"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/f2/mother", "irina_nikolaevna_svischeva"),
       mention("r1:Эммануиловка/627-255-461/1898/birth/m9/mother", "irina_nikolaevna_svischeva"))

person("ivan_mihajlovich_svischev",
       mention("r1:Эммануиловка/627-255-260/1880/birth/m5/father", "ivan_mihajlovich_svischev"),
       mention("r1:Эммануиловка/627-255-350/1888/birth/f15/father", "ivan_mihajlovich_svischev"),
       mention("r1:Эммануиловка/627-255-359/1889/birth/m31/father", "ivan_mihajlovich_svischev"),
       mention("r1:Эммануиловка/627-255-388/1892/birth/f27/father", "ivan_mihajlovich_svischev"),
       mention("r1:Эммануиловка/627-255-436/1896/birth/f2/father", "ivan_mihajlovich_svischev"),
       mention("r1:Эммануиловка/627-255-461/1898/birth/m9/father", "ivan_mihajlovich_svischev"))

# ai: Жена Михаила Кирилловича, мать двойни 1872 года (женская № 12 и 13; имя там читается
# ai: неуверенно, по сказке ей около 48 лет). В записи 1860 года (мужская № 6) она «Устинья
# ai: Ермилова», в сказке 1858 года, в 1862 и 1865 годах — Павлова.
person("justina_pavlovna_svischeva",
       mention("r1:Марьино/12-1-2117/1858/household/15/member7", "justina_pavlovna_svischova"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m6/mother", "justina_ermilovna_svischova"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m6/mother", "justina_pavlovna_svischova"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f6ж/mother", "justina_pavlovna_svischova"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m18/mother", "justina_pavlovna_svischeva"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f12/mother", "justina_pavlovna_svischeva"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f13/mother", "justina_pavlovna_svischeva"),
       name=Name(patronymic="Павловна", surname="Свищева", aliases=["Свищова", "Ермолаевна"]))

# ai: Отец Герасима (погребение 1865, мужская № 6) и двойни 1872 года (рождения, женская № 12 и 13;
# ai: погребения, женская № 11 и 12), поручитель 1872 года (№ 6).
person("mihail_kirillovich_svischev",
       mention("r1:Марьино/12-1-2117/1858/household/15/member2", "mihail_kirillovich_svischov"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m6/father", "mihail_kirillovich_svischov"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m6/father", "mihail_kirillovich_svischov"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/f6ж/father", "mihail_kirillovich_svischov"),
       mention("r1:Эммануиловка/627-255-173/1865/death/m6/relative1", "mihail_svischev"),
       mention("r1:Эммануиловка/627-255-173/1865/birth/m18/father", "mihail_kirillovich_svischev"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f12/father", "mihail_kirillovich_svischev"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/f13/father", "mihail_kirillovich_svischev"),
       mention("r1:Эммануиловка/627-255-201/1872/death/f11/relative1", "mihail_kirillovich_svischev"),
       mention("r1:Эммануиловка/627-255-201/1872/death/f12/relative1", "mihail_kirillovich_svischev"),
       mention("r1:Эммануиловка/627-255-201/1872/marriage/6/witness4", "mihail_kirillovich_svischev"),
       name=Name(surname="Свищев", aliases=["Свищов"]))

# ai: Одна из двойни: родилась 3.04.1872 (женская № 13), погребена 19.05.1872 (женская № 11) в 1
# ai: месяц.
person("aleksandra_mihajlovna_svischeva",
       mention("r1:Эммануиловка/627-255-201/1872/birth/f13/child", "aleksandra_mihajlovna_svischeva"),
       mention("r1:Эммануиловка/627-255-201/1872/death/f11/deceased", "aleksandra_mihajlovna"))

# ai: Одна из двойни: родилась 3.04.1872 (женская № 12), погребена 5.06.1872 (женская № 12) в 2
# ai: месяца.
person("marija_mihajlovna_svischeva",
       mention("r1:Эммануиловка/627-255-201/1872/birth/f12/child", "marija_mihajlovna_svischeva"),
       mention("r1:Эммануиловка/627-255-201/1872/death/f12/deceased", "marija_mihajlovna"))

# ai: Родилась 21.10.1871 (женская № 25), погребена 28.11.1871 (женская № 17), возраст записан «7
# ai: недель».
person("pelageja_jakovlevna_svischeva",
       mention("r1:Эммануиловка/627-255-195/1871/birth/f25/child", "pelageja_jakovlevna_svischeva"),
       mention("r1:Эммануиловка/627-255-195/1871/death/f17/deceased", "pelageja_jakovlevna"))

# ai: Сын Михаила Кирилловича «от первой жены» (сказка 1858 года, двор 15, 9 лет), отец Пелагеи
# ai: (рождение 1871, женская № 25; погребение, женская № 17), жена Евдокия Флоровна. Других Яковов
# ai: Михайловичей среди Свищёвых в книгах нет; восприемник 1860 года (мужская № 26) не сведён:
# ai: этому Якову было бы около 11 лет.
person("jakov_mihajlovich_svischev",
       mention("r1:Марьино/12-1-2117/1858/household/15/member3", "jakov_mihajlovich_svischov"),
       mention("r1:Эммануиловка/627-255-195/1871/birth/f25/father", "jakov_mihajlovich_svischev"),
       mention("r1:Эммануиловка/627-255-195/1871/death/f17/relative1", "jakov_mihajlovich_svischev"),
       name=Name(aliases=["Свищов"]))

# ai: Евдокия Васильевна Прошкина из Николаевки, невеста Козьмы Кирилловича Свищова (1861 № 4), мать
# ai: Григория (рождение 1863, мужская № 31) и Степана (1872, мужская № 10).
person("evdokija_vasilevna_svischova",
       mention("r1:Эммануиловка/627-255-167/1861/marriage/4/bride", "evdokija_vasilevna_proshkina"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/m31/mother", "evdokija_vasilevna_svischeva"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m30/mother", "evdokija_fedorovna_svischova"),
       mention("r1:Эммануиловка/627-255-201/1872/birth/m10/mother", "evdokija_vasilevna_svischeva"),
       mention("r1:Эммануиловка/627-255-213/1874/birth/m16/mother", "evdokija_vasilevna_svischeva"),
       name=Name(aliases=["Свищова", "Федоровна"]))

# ai: Сын Михаила Кирилловича, родился 27.02.1862 (мужская № 6), погребён 16.05.1865 в 3 года.
person("gerasim_mihajlovich_svischev_1862",
       mention("r1:Эммануиловка/627-255-169/1862/birth/m6/child", "gerasim_mihajlovich_svischov"),
       mention("r1:Эммануиловка/627-255-173/1865/death/m6/deceased", "gerasim_mihajlovich_svischev"),
       name=Name(surname="Свищев", aliases=["Свищов"]))
