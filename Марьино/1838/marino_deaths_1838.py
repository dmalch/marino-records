from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import NATURAL
from corpus.statuses import (NARYSHKIN_DL_PEASANT_FEMALE, NARYSHKIN_DL_PEASANT_MALE,
                             NARYSHKIN_DL_PEASANT_WIDOW)

# ai: Source: ГАРО ф.627 оп.255 д.79 — сборник МК Шацкого уезда за 1838 г., книга № 74 Богоявленской
# ai: церкви с. Шаморга (скачан из ЕГИС АНРО). Умершие — сканы 0173–0175, лл. 233–235 карандашом
# ai: (19–21 чернилами); лл. 231–232 (17–18) в АНРО не отсканированы — часть 2 кончается на л. 230
# ai: подписями, так что это, вероятно, чистые листы. The book writes one day per death (no burial day).
# ai: Read for Марьино on 2026-10-31; the owner proofread it against the scans on 20.12.2026.
# ai: Ж. №6 (21.07, «деревни Мануйловой вдова Настасья Акимова …», 67) is Эммануиловка's, not taken.
# ai: Статус по умолчанию — крестьяне помещика Д. Л. Нарышкина: над записями села книга пишет
# ai: «Села Шаморги … Дмитрія Львовича Нарышкина крестьяне», деревни ниже — «того жъ господина»
# ai: (так решил владелец 20.12.2026; corpus/statuses_marino.py).
marino_deaths_1838 = death_records(
    "ГАРО", "627", "255", "79", "Шаморга", "Богоявленская", 1838,
    *page("234",
          *death_month(Month.AUGUST,
                       death(14, Gender.MALE, 5,
                             deceased=person("Ѳеодоръ"), age="4 мес",
                             relatives=[relative(person("Илья", "Денисовъ", "Калдашевъ"), Relationship.FATHER)]),
                       death(10, Gender.FEMALE, 26,
                             deceased=person("Стефанида", "Григорьева", "Чулина", status=NARYSHKIN_DL_PEASANT_WIDOW),
                             age=74, cause_of_death=NATURAL),
                       ),
          ),
    defaults=RecordDefaults(residence="Марьино", status_male=NARYSHKIN_DL_PEASANT_MALE, status_female=NARYSHKIN_DL_PEASANT_FEMALE),
)
