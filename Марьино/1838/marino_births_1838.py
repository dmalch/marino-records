from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, birth, birth_month,
                          birth_records, page, person, relative)
from corpus.statuses import (NARYSHKIN_DL_PEASANT_FEMALE, NARYSHKIN_DL_PEASANT_MALE,
                             NARYSHKIN_DL_PEASANT_SPOUSE, NARYSHKIN_DL_PEASANT_WIDOW,
                             NARYSHKIN_DL_PEASANT_WIFE)
from verso.ru.dsl.statuses import SOLDIER_WIFE

# ai: Source: ГАРО ф.627 оп.255 д.79 — сборник МК Шацкого уезда за 1838 г., книга № 74 Богоявленской
# ai: церкви с. Шаморга (скачан из ЕГИС АНРО, сканы 0157–0175). До 1860 г. Марьино — приход Шаморги.
# ai: Листы — карандашные (архивные), 215–235; чернилами книга нумерует их 1–21.
# ai: Read for Марьино on 2026-10-31; the owner proofread it against the scans on 20.12.2026.
# ai: Each entry from outside Шаморга names its village («деревни Марьиной», «деревни Мануйловой»);
# ai: an entry naming none is Шаморга's. Taken: every entry naming Марьино, including those where
# ai: only a godparent is from Марьино. The book gives one date per birth and a christening day.
# ai: Статус по умолчанию — крестьяне помещика Д. Л. Нарышкина: над записями села книга пишет
# ai: «Села Шаморги … Дмитрія Львовича Нарышкина крестьяне», деревни ниже — «того жъ господина»
# ai: (так решил владелец 20.12.2026; corpus/statuses_marino.py).
marino_births_1838 = birth_records(
    "ГАРО", "627", "255", "79", "Шаморга", "Богоявленская", 1838,
    *page("215",
          *birth_month(Month.JANUARY,
                       birth(1, Gender.FEMALE, 1, 1,
                             child=person("Анисья"),
                             father=person("Степанъ", "Даниловъ", "Тюрниховъ", residence="Шаморга"),
                             mother=person("Матрона", "Онисимова"),
                             god_parent1=person("Иванъ", "Филипповъ", "Калдашевъ", residence="Шаморга"),
                             god_parent2=person("Ирина", "Иванова", status=NARYSHKIN_DL_PEASANT_SPOUSE),
                             relatives=[relative(person("Алексей", "Яковлевъ", "Кажуринъ"), Relationship.HUSBAND, "восприемника №2")]),
                       ),
          ),
    *page("215об",
          *birth_month(Month.JANUARY,
                       birth(1, Gender.MALE, 2, 2,
                             child=person("Филиппъ"),
                             father=person("Дмитрій", "Феодоровъ", "Кажуринъ"),
                             mother=person("Праскева", "Андрѣева"),
                             god_parent1=person("Семенъ", "Евтѣевъ", "Епишкинъ"),
                             god_parent2=person("Агафья", "Григорьева", status=NARYSHKIN_DL_PEASANT_SPOUSE),
                             relatives=[relative(person("Феодоръ", "Матвѣевъ", "Моринъ"), Relationship.HUSBAND, "восприемника №2")]),
                       ),
          ),
    *page("218",
          *birth_month(Month.MARCH,
                       birth(17, Gender.MALE, 6, 6,
                             child=person("Герасимъ", comment="незаконнорожденный"),
                             mother=person("Степанида", "Михайлова", "Епишкина", status=NARYSHKIN_DL_PEASANT_WIDOW),
                             god_parent1=person("Матвѣй", "Ивановъ", "Баяриновъ"),
                             god_parent2=person("Евдокія", "Михайлова", residence="Мануилово", status=NARYSHKIN_DL_PEASANT_SPOUSE),
                             relatives=[relative(person("Илья", "Казминъ", "Умоткинъ"), Relationship.HUSBAND, "восприемника №2")]),
                       ),
          ),
    *page("219",
          *birth_month(Month.MARCH,
                       birth(20, Gender.FEMALE, 20, 20,
                             child=person("Дарья"),
                             father=person("Филиппъ", "Васильевъ", "Епишкинъ"),
                             mother=person("Марья", "Дмитріева"),
                             god_parent1=person("Дмитрій", "Федоровъ", "Кажуринъ"),
                             god_parent2=person("Праскева", "Лаврентьева", status=NARYSHKIN_DL_PEASANT_SPOUSE),
                             relatives=[relative(person("Андрей", "Ефимовъ", "Галушкинъ"), Relationship.HUSBAND, "восприемника №2")]),
                       ),
          ),
    *page("220",
          *birth_month(Month.APRIL,
                       birth(24, Gender.MALE, 4, 4,
                             child=person("Василій"),
                             father=person("Иванъ", "Савостьяновъ", "Калатилинъ"),
                             mother=person("Анисья", "Никифорова"),
                             god_parent1=person("Михаилъ", "Ивановъ", "Курносовъ", residence="Шаморга", comment="деревня не названа"),
                             god_parent2=person("Устинія", "Матвѣева", status=NARYSHKIN_DL_PEASANT_SPOUSE),
                             relatives=[relative(person("Павелъ", "Авксентьевъ", "Моринъ"), Relationship.HUSBAND, "восприемника №2")]),
                       birth(26, Gender.MALE, 18, 18,
                             child=person("Феодоръ"),
                             father=person("Илья", "Денисовъ", "Калдашевъ"),
                             mother=person("Праскева", "Ильина"),
                             god_parent1=person("Гавріилъ", "Ивановъ", "Плёхинъ"),
                             god_parent2=person("Степанида", "Андрѣева", "Бритькова", status=SOLDIER_WIFE)),
                       ),
          ),
    defaults=RecordDefaults(
        residence="Марьино",
        status_male=NARYSHKIN_DL_PEASANT_MALE,
        status_female=NARYSHKIN_DL_PEASANT_FEMALE,
        status_mother=NARYSHKIN_DL_PEASANT_WIFE,
    ),
)
