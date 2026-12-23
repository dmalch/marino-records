from verso.ru.dsl import listed_person, name_list_records, person

# ai: «Списки избирателей на выборах в Учредительное собрание», с. Марьино, 1917 г.
# ai: Плоский именной список (№ / ФИО / возраст / год рождения). Возраст — единственный
# ai: демографический признак; год рождения вычисляется как 1917 − возраст.
# ai: Источник: ГАТО ф.1068 оп.1 д.1884 — 117-й Мануиловский участок
# ai: (д. Важная, д. Марьина, с. Мануйлово), ноябрь 1917 г. (см. Марьино/ARCHIVES.md).
marino_name_lists_1917 = name_list_records(
    "ГАТО", "1068", "1", "1884", "Марьино", 1917,
    # ai: Коржавины (№ 197–202)
    listed_person(197, person("Алексей", "Акимов", "Коржавин"), age=40, reviewed=False),
    listed_person(198, person("Александра", "Миронова", "Коржавина"), age=51, reviewed=False),
    listed_person(199, person("Александра", "Михайлова", "Коржавина"), age=58, reviewed=False),
    listed_person(200, person("Варвара", "Николаева", "Коржавина"), age=26, reviewed=False),
    listed_person(201, person("Дмитрий", "Акимов", "Коржавин"), age=58, reviewed=False),
    listed_person(202, person("Мария", "Димитриева", "Коржавина"), age=22, reviewed=False),
    # ai: Мыльниковы (№ 373–383, 400–403)
    listed_person(373, person("Анастасия", "Васильева", "Мыльникова"), age=62, reviewed=False),
    listed_person(374, person("Александра", "Сергеева", "Мыльникова"), age=37, reviewed=False),
    listed_person(375, person("Евдокия", "Григорьева", "Мыльникова"), age=27, reviewed=False),
    listed_person(376, person("Егор", "Иванов", "Мыльников"), age=41, reviewed=False),
    listed_person(377, person("Иван", "Димитриев", "Мыльников"), age=58, reviewed=False),
    listed_person(378, person("Мария", "Гаврилова", "Мыльникова"), age=58, reviewed=False),
    listed_person(379, person("Николай", "Егоров", "Мыльников"), age=40, reviewed=False),
    listed_person(380, person("Степанида", "Петрова", "Мыльникова"), age=40, reviewed=False),
    listed_person(381, person("Семен", "Иванов", "Мыльников"), age=62, reviewed=False),
    listed_person(382, person("Татьяна", "Макарова", "Мыльникова"), age=88, reviewed=False),
    listed_person(383, person("Татьяна", "Павлова", "Мыльникова"), age=30, reviewed=False),
    listed_person(400, person("Василий", "Иванов", "Мыльников"), age=27, reviewed=False),
    listed_person(401, person("Михаил", "Иванов", "Мыльников"), age=21, reviewed=False),
    listed_person(402, person("Василий", "Семенов", "Мыльников"), age=40, reviewed=False),
    listed_person(
        403,
        person("Иван", "Семенов", "Мыльников"),
        age=40,
        comment=(
            "В списке указан возраст 30 и год рождения 1887 — ошибка; "
            "фактически ≈40 лет (год рождения ≈1877)."
        ), reviewed=False,
    ),
    document_type="Список избирателей на выборах в Учредительное собрание",
    document_type_genitive="Списка избирателей",
    district="117-й Мануиловский участок",
)
