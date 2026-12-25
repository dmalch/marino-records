# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Зять Павла Степановича Головачёва (сказка 1858 года, двор 57; 41 год в 1850-м, умер в 1852
# ai: году). В 1839 году — «Кирпичевъ», отец Екатерины, погребённой в июле в 2 года (женская № 20).
person("maksim_efimovich_kirpichev",
       mention("r1:Марьино/12-1-2117/1858/household/57/member3", "maksim_efimovich"),
       mention("r1:Шаморга/627-255-83/1839/death/f20/relative1", "maksim_efimovich_kirpichev"))

# ai: Отец невесты 1839 года (№ 10) и «Казма Яковлевъ», отец Ивана, погребённого в мае 1839 года в 3
# ai: года (мужская № 7). Фамилии во второй записи нет, но другого Козьмы Яковлевича в книгах нет.
person("kuzma_jakovlevich_kirpichev",
       mention("r1:Шаморга/627-255-83/1839/marriage/10/relative2", "kuzma_jakovlevich_kirpichev"),
       mention("r1:Шаморга/627-255-83/1839/death/m7/relative1", "kuzma_jakovlevich"))
