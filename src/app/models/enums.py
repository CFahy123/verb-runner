from enum import Enum


class LingusticTenseEnum(str, Enum):
    PRESENT = "present"
    PRETERITE = "preterite"
    IMPERFECT = "imperfect"
    FUTURE = "future"
    CONDITIONAL = "conditional"
    PRESENT_SUBJUNCTIVE = "present_subjunctive"
    IMPERFECT_SUBJUNCTIVE = "imperfect_subjunctive"

class LingusticPersonNameEnum(str, Enum):
    FIRST = "first_person"
    SECOND = "second_person"
    THIRD = "third_person"

class LinguisticPersonTypeEnum(str, Enum):
    SINGULAR = "singular"
    PLURAL = "plural"


class LingusticMoodEnum(str, Enum):
    INDICATIVE = "indicative"
    SUBJUNCTIVE = "subjunctive"
    IMPERATIVE = "imperative"
