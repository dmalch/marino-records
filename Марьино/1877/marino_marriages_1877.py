from verso.ru.dsl import (Month, RecordDefaults, Side, marriage, marriage_month, marriage_records,
                          person)
from verso.ru.dsl.statuses import (PEASANT_DAUGHTER_MAIDEN, PEASANT_FEMALE, PEASANT_MAIDEN,
                                   PEASANT_MALE, PEASANT_WIDOW, SOLDIER)

# ai: Source: ГАРО ф.627 оп.255 д.237 (Сергиевская церковь с. Эммануиловка, 1877).
# ai: Read in full for Марьино on 2026-09-27; records added by that sweep are reviewed=False.
marino_marriages_1877 = marriage_records(
    "ГАРО", "627", "255", "237", "Эммануиловка", "Сергиевская", 1877,
    *marriage_month(Month.APRIL,
                    marriage(7, 3,
                             groom=person("Егоръ", "Феодоровъ", "Зрюевъ"), groom_age=18, groom_marriage_num=1,
                             bride=person("Анастасія", "Петрова", "Чуева", residence="Шаморга", status=PEASANT_MAIDEN), bride_age=21, bride_marriage_num=1,
                             witness1=person("Василій", "Филатовъ", "Моѵсеевъ", side=Side.GROOM),
                             witness2=person("Гавріилъ", "Сергѣевъ", "Калугинъ", side=Side.GROOM),
                             witness3=person("Иванъ", "Никитинъ", "Толмачевъ", side=Side.BRIDE),
                             witness4=person("Тимофей", "Борисовъ", "Калугинъ", status=SOLDIER, side=Side.BRIDE),
                             page="220об"),
                    ),
    *marriage_month(Month.JUNE,
                    marriage(14, 29,
                             groom=person("Иванъ", "Андрѣевъ", "Буряковъ", residence="Мануилово"), groom_age=20, groom_marriage_num=1,
                             bride=person("Агафья", "Яковлева", "Посовинкина", residence="Кормилица", status=PEASANT_WIDOW), bride_age=23, bride_marriage_num=2,
                             witness1=person("Николай", "Ефимовъ", "Моѵсеевъ", residence="Мануилово", side=Side.GROOM),
                             witness2=person("Нестеръ", "Касминъ", "Толмачевъ", residence="Мануилово", side=Side.GROOM),
                             witness3=person("Касма", "Кирилловъ", "Свищевъ", status=SOLDIER, side=Side.BRIDE),
                             witness4=person("Семенъ", "Васильевъ", "Толмачевъ", residence="Мануилово", side=Side.BRIDE),
                             page="221об"),
                    ),
    defaults=RecordDefaults(
        residence="Марьино",
        status_male=PEASANT_MALE,
        status_female=PEASANT_FEMALE,
        status_bride=PEASANT_DAUGHTER_MAIDEN,
        status_groom=PEASANT_MALE
    ),
)
