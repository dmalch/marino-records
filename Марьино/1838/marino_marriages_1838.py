from verso.ru.dsl import (Month, RecordDefaults, Relationship, Side, marriage, marriage_month,
                          marriage_records, page, person, relative)
from corpus.statuses import (NARYSHKIN_DL_PEASANT_FEMALE, NARYSHKIN_DL_PEASANT_MAIDEN,
                             NARYSHKIN_DL_PEASANT_MALE)

# ai: Source: ГАРО ф.627 оп.255 д.79 — сборник МК Шацкого уезда за 1838 г., книга № 74 Богоявленской
# ai: церкви с. Шаморга (скачан из ЕГИС АНРО). Браки — сканы 0169–0172, лл. 227–230 карандашом.
# ai: Read for Марьино on 2026-10-31; the owner proofread it against the scans on 20.12.2026.
# ai: This book gives no ages. Only one wedding of the year names Марьино, and only for a surety;
# ai: the couple and the other sureties are named without a village, i.e. are Шаморга's.
# ai: Статус по умолчанию — крестьяне помещика Д. Л. Нарышкина: над записями села книга пишет
# ai: «Села Шаморги … Дмитрія Львовича Нарышкина крестьяне», деревни ниже — «того жъ господина»
# ai: (так решил владелец 20.12.2026; corpus/statuses_marino.py).
marino_marriages_1838 = marriage_records(
    "ГАРО", "627", "255", "79", "Шаморга", "Богоявленская", 1838,
    *page("228",
          *marriage_month(Month.APRIL,
                          marriage(8, 10,
                                   groom=person("Антонъ", "Григорьевъ", "Кодыковъ", residence="Шаморга"),
                                   bride=person("Гликерія", "Григорьева", residence="Шаморга"),
                                   witness1=person("Михаилъ", "Степановъ", "Касячковъ", residence="Шаморга", side=Side.GROOM, comment="деревня не названа"),
                                   witness2=person("Иванъ", "Григорьевъ", "Кукушкинъ", side=Side.GROOM),
                                   witness3=person("Михаилъ", "Ивановъ", "Курносовъ", residence="Шаморга", side=Side.BRIDE, comment="деревня не названа"),
                                   witness4=person("Василій", "Андрѣевъ", "Кодыковъ", residence="Шаморга", side=Side.BRIDE, comment="деревня не названа"),
                                   relatives=[relative(person("Григорій", "Ивановъ", "Шляевъ", residence="Шаморга"), Relationship.FATHER, "невеста")]),
                          ),
          ),
    defaults=RecordDefaults(
        residence="Марьино",
        status_male=NARYSHKIN_DL_PEASANT_MALE,
        status_female=NARYSHKIN_DL_PEASANT_FEMALE,
        status_bride=NARYSHKIN_DL_PEASANT_MAIDEN,
        status_groom=NARYSHKIN_DL_PEASANT_MALE,
    ),
)
