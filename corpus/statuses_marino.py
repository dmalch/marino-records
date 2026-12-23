"""The landlords' statuses of Марьино's books: the Нарышкины.

One of the villages' modules of the corpus's statuses: `corpus.statuses` gathers them under the
name the DSL imports and the library reads; a village's public repository (tools/publish_village) carries its
own module alone. Their names are in every record's ratchet print: renaming one is DSL v2, never a cleanup.
"""
from verso.ru.dsl import Gender, Status

# In definition order, not sorted: the order is the catalog's (corpus/statuses.py gathers
# the villages' modules in it).
__all__ = [  # noqa: RUF022
    "NARYSHKIN_DL_PEASANT_MALE",
    "NARYSHKIN_DL_PEASANT_FEMALE",
    "NARYSHKIN_DL_PEASANT_WIFE",
    "NARYSHKIN_DL_PEASANT_SPOUSE",
    "NARYSHKIN_DL_PEASANT_MAIDEN",
    "NARYSHKIN_DL_PEASANT_WIDOW",
    "NARYSHKIN_DL_PEASANT_SON",
    "NARYSHKIN_DL_PEASANT_DAUGHTER",
]

# Landlord peasants — Дмитрий Львович Нарышкин (Шаморга and its деревни, Марьино among them;
# the books of the Богоявленская church of Шаморга, 1838 and 1839). The books do not style
# each person: the owner stands once, over the village's entries — «Села Шаморги Его
# Высокопревосходительства обер-егермейстера и разных орденов кавалера Дмитрія Львовича
# Нарышкина крестьяне» (1838, ч. 1, л. 215; 1839, ч. 2) — and the entries of the деревни
# under it say «того жъ господина». So these are the book's DEFAULTS (RecordDefaults), as
# SHEPELEV_PEASANT is for Дмитриевы Горы. The wording «помещика Дмитрия Львовича
# Нарышкина» is the owner's ruling (20.12.2026); the title stays in the DSL's comments.
# The roles are the catalog's peasant roles the two books use (PEASANT_MALE … PEASANT_DAUGHTER),
# each with the estate; SON and DAUGHTER are what `child_status_for` gives a newborn.
NARYSHKIN_DL_PEASANT_MALE = Status("крестьянин помещика Дмитрия Львовича Нарышкина", Gender.MALE)
NARYSHKIN_DL_PEASANT_FEMALE = Status("крестьянка помещика Дмитрия Львовича Нарышкина", Gender.FEMALE)
NARYSHKIN_DL_PEASANT_WIFE = Status("законная жена крестьянина помещика Дмитрия Львовича Нарышкина", Gender.FEMALE)
NARYSHKIN_DL_PEASANT_SPOUSE = Status("крестьянская жена помещика Дмитрия Львовича Нарышкина", Gender.FEMALE)
NARYSHKIN_DL_PEASANT_MAIDEN = Status("крестьянская девица помещика Дмитрия Львовича Нарышкина", Gender.FEMALE)
NARYSHKIN_DL_PEASANT_WIDOW = Status("вдова из крестьян помещика Дмитрия Львовича Нарышкина", Gender.FEMALE)
NARYSHKIN_DL_PEASANT_SON = Status("крестьянский сын помещика Дмитрия Львовича Нарышкина", Gender.MALE)
NARYSHKIN_DL_PEASANT_DAUGHTER = Status("крестьянская дочь помещика Дмитрия Львовича Нарышкина", Gender.FEMALE)

# No estate under several bases: nothing for `child_status_for` or PSA to alias.
CHILD_ESTATE_ALIASES: dict[str, str] = {}
ESTATE_ALIASES: dict[str, str] = {}
