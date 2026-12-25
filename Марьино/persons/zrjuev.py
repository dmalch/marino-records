# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("anastasija_ivanovna_mylnikova_2",
       mention("r1:Эммануиловка/627-255-260/1880/birth/f25/child", "anastasija_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-476/1899/marriage/4/bride", "anastasija_ivanovna_mylnikova"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/m40/mother", "anastasija_ivanovna_zrjueva"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/m3/mother", "anastasija_ivanovna_zrjueva"),
       mention("r1:Эммануиловка/627-255-578/1907/birth/f20/mother", "anastasija_ivanovna_zrjueva"))

person("andrej_egorovich_zrjuev",
       mention("r1:Эммануиловка/627-255-452/1897/birth/m21/godfather", "andrej_egorovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-476/1899/marriage/4/groom", "andrej_egorovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-476/1899/birth/m12/godfather", "andrej_egorovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/m40/father", "andrej_georgievich_zrjuev"),
       mention("r1:Эммануиловка/627-255-518/1902/birth/m3/father", "andrej_georgievich_zrjuev"),
       mention("r1:Эммануиловка/627-255-578/1907/birth/f20/father", "andrej_egorovich_zrjuev"),
       mention("r1:Эммануиловка/627-279-8/1908/birth/f17/godfather", "andrej_egorovich_zrjuev"),
       name=Name(patronymic="Георгиевич", aliases=["Егорович"]))

person("vasilij_egorovich_zrjuev",
       mention("r1:Эммануиловка/627-279-37/1911/marriage/8/groom", "vasilij_egorovich_zrjuev"),
       mention("r1:Эммануиловка/627-279-74/1915/birth/m5/father", "vasilij_egorovich_zrjuev"))

person("anastasija_petrovna_zrjueva",
       mention("r1:Эммануиловка/627-255-452/1897/birth/m25/mother", "anastasija_petrovna_zrjueva"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/f5/mother", "anastasija_petrovna_zrjueva"),
       mention("r1:Эммануиловка/627-255-237/1877/marriage/7/bride", "anastasija_petrovna_chueva"))

person("egor_fedorovich_zrjuev",
       mention("r1:Эммануиловка/627-255-452/1897/birth/m25/father", "egor_fedorovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-487/1900/birth/f5/father", "georgij_fedorovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-237/1877/marriage/7/groom", "egor_fedorovich_zrjuev"))

# ai: В сказке 1858 года (двор 14) ему 40 лет; восприемник 1862 года (мужская № 11) вместе с
# ai: Настасьей Филипповной, женой его брата Фёдора.
person("vasilij_zaharovich_zrjuev",
       mention("r1:Марьино/12-1-2117/1858/household/14/member2", "vasilij_zaharovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m11/godfather", "vasilij_zaharovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-677/1864/birth/m15/godfather", "vasilij_zaharovich_zrjuev"))

# ai: Жена Фёдора Захаровича (сказка 1858 года, двор 14, 37 лет), погребена в 1872 году (женская №
# ai: 4), возраст записан 50 лет.
person("anastasija_filippovna_zrjueva",
       mention("r1:Марьино/12-1-2117/1858/household/14/member7", "anastasija_filippovna_zrjueva"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m11/godmother", "anastasija_filippovna_zrjueva"),
       mention("r1:Эммануиловка/627-255-201/1872/death/f4/deceased", "anastasija_filippovna_zrjueva"))

person("anna_vasilevna_zrjueva",
       mention("r1:Марьино/12-1-2117/1858/household/14/member6", "anna_vasilevna_zrjueva"),
       mention("r1:Эммануиловка/627-255-169/1862/birth/m27/godmother", "anna_vasilevna_zrjueva"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/5/bride", "anna_vasilevna_zrjueva"))

# ai: В сказке 1858 года (двор 14) ему 34 года, жена Настасья Филипповна; восприемник 1860 года
# ai: (женская № 7), поручитель 1872 года (№ 6) при женитьбе брата Андрея Захаровича.
person("fedor_zaharovich_zrjuev",
       mention("r1:Марьино/12-1-2117/1858/household/14/member3", "fedor_zaharovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/f7/godfather", "fedor_zaharovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-171/1863/marriage/1/witness1", "fedor_zaharovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/5/witness3", "fedor_zaharovich_zrjuev"),
       mention("r1:Эммануиловка/627-255-201/1872/marriage/6/witness1", "fedor_zaharovich_zrjuev"))
