The data model

I would divide the database into three logical domains:

    1) Linguistic data: what the language is and how verbs work.

   Later  Learning data: what exercises are available.

   Later  User data: what learners have done and how they are progressing.

| Table           | Purpose                                  |
|-----------------|-----------------------------------------|
| languages       | Spanish and future languages         |
| verbs           | Infinitives such as comer,vivir,     |
| verb_categories | Regular, irregular, reflexive, etc.  |
| tenses          | Present, preterite, imperfect, etc.      |
| moods           | Indicative, subjunctive, imperative     |
| persons         | First, second and third person        |
| persons_type    | singular, plurarl           |
| conjugations    | Actual conjugated verb forms     |


{
  "id": 101,
  "language_code": "es",
  "infinitive": "hablar",
  "translation": "to speak",
  "verb_type": "regular",
  "conjugation_group": "ar"
}