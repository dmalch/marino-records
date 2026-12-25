# ai: Марьино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Глава двора 54 в сказке 1858 года (41 год в 1850-м); отец Стефана, погребённого в июне 1839
# ai: года одного года от роду (мужская № 8).
person("andrej_sergeevich_burjakov",
       mention("r1:Марьино/12-1-2117/1858/household/54/member1", "andrej_sergeevich_burjakov"),
       mention("r1:Шаморга/627-255-83/1839/death/m8/relative1", "andrej_sergeevich_burjakov"))
