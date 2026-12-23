from verso.ru.dsl import (Month, RecordDefaults, Relationship, Side, marriage, marriage_month,
                          marriage_records, page, person, relative)
from corpus.statuses import (NARYSHKIN_DL_PEASANT_FEMALE, NARYSHKIN_DL_PEASANT_MAIDEN,
                             NARYSHKIN_DL_PEASANT_MALE, NARYSHKIN_DL_PEASANT_WIDOW)

# ai: Source: ГАРО ф.627 оп.255 д.83 — сборник МК Шацкого уезда за 1839 г., раздел Богоявленской
# ai: церкви с. Шаморга (скачан из ЕГИС АНРО, сканы 0160–0180). До 1860 г. Марьино — приход Шаморги.
# ai: Листы — по карандашной (архивной) нумерации дела; чернилами книга нумерует их 23–48
# ai: (лл. 186–190 = 24–28 чернилами). Сохранились только браки и умершие.
# ai: Read for Марьино on 2026-10-31 (браки — сканы 0161–0165); held as reviewed=False until the
# ai: owner proofreads the scans. Each entry names its village («Деревни Марьиной …»); an entry
# ai: without one is Шаморга's, so only the entries naming Марьино are taken.
# ai: Статус по умолчанию — крестьяне помещика Д. Л. Нарышкина: над записями села книга пишет
# ai: «Села Шаморги … Дмитрія Львовича Нарышкина крестьяне», деревни ниже — «того жъ господина»
# ai: (так решил владелец 20.12.2026; corpus/statuses_marino.py).
marino_marriages_1839 = marriage_records(
    "ГАРО", "627", "255", "83", "Шаморга", "Богоявленская", 1839,
    *page("187об-188",
          *marriage_month(Month.APRIL,
                          marriage(10, 2,
                                   groom=person("Иванъ", "Абрамовъ"),
                                   groom_age=21, groom_marriage_num=1,
                                   bride=person("Варвара", "Космина"), bride_age=18, bride_marriage_num=1,
                                   relatives=[relative(person("Абрамъ", "Ипатовъ", "Бѣляковъ"), Relationship.FATHER, "жених"),
                                              relative(person("Косьма", "Яковлевъ", "Кирпичевъ"), Relationship.FATHER, "невеста")],
                                   witness1=person("Павелъ", "Степановъ", "Кирпичевъ", side=Side.GROOM),
                                   witness2=person("Иванъ", "Григорьевъ", "Казенновъ", side=Side.GROOM),
                                   witness3=person("Павелъ", "Яковлевъ", "Кирпичевъ", side=Side.BRIDE),
                                   witness4=person("Прокопій", "Андрѣевъ", "Авсянкинъ", side=Side.BRIDE),
                                   comment="венчание на Красную горку; «тойже деревни» — невеста и поручители из Марьина"),
                          ),
          ),
    *page("189об-190",
          *marriage_month(Month.SEPTEMBER,
                          marriage(13, 26,
                                   groom=person("Никита", "Васильевъ"), groom_age=21, groom_marriage_num=1,
                                   bride=person("Фекла", "Кондратова", "Сахарова", residence="Шаморга", status=NARYSHKIN_DL_PEASANT_WIDOW, comment="деревня не названа"),
                                   bride_age=23, bride_marriage_num=2,
                                   relatives=[relative(person("Василій", "Александровъ", "Епишкинъ"), Relationship.FATHER, "жених")],
                                   witness1=person("Спиридонъ", "Федоровъ", "Епишкинъ", side=Side.GROOM),
                                   witness2=person("Матвей", "Ивановъ", "Баяриновъ", side=Side.GROOM),
                                   witness3=person("Яковъ", "Матвѣевъ", "Моринъ", side=Side.BRIDE),
                                   witness4=person("Иванъ", "Григорьевъ", "Кукушкинъ", side=Side.BRIDE)),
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
