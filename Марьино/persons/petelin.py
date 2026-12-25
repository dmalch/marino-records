# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: В сказке 1858 года (двор 22) — Григорий Иванов и жена Аксинья Фёдорова, обоим по 51 году. Она
# ai: погребена 5.02.1862 в 62 года, при муже.
person("grigorij_ivanovich_petelin",
       mention("r1:Марьино/12-1-2117/1858/household/22/member1", "grigorij_ivanovich_petelin"),
       mention("r1:Эммануиловка/627-255-167/1861/marriage/8/witness3", "grigorij_ivanovich_petelin"),
       mention("r1:Эммануиловка/627-255-169/1862/death/f2/relative1", "grigorij_ivanovich_petelin"),
       mention("r1:Эммануиловка/627-255-677/1864/marriage/2/witness4", "grigorij_ivanovich_petelin"))

person("ksenija_fedorovna_petelina",
       mention("r1:Марьино/12-1-2117/1858/household/22/member4", "ksenija_fedorovna_petelina"),
       mention("r1:Эммануиловка/627-255-169/1862/death/f2/deceased", "ksenija_fedorovna_petelina"))

# ai: «Крестьянская жена», восприемница 1860 года (мужская № 18) и мать Николая (рождение 1860,
# ai: мужская № 26, муж Николай Петелин). Это не дочь Григория Петелина из двора 22 сказки 1858
# ai: года: та 14½ лет, девица.
person("anastasija_grigorevna_petelina",
       mention("r1:Эммануиловка/627-255-165/1860/birth/m18/godmother", "anastasija_grigorevna_petelina"),
       mention("r1:Эммануиловка/627-255-165/1860/birth/m26/mother", "anastasija_grigorevna_petelina"),
       mention("r1:Эммануиловка/627-255-171/1863/birth/f14/godmother", "anastasija_grigorevna_petelina"))
