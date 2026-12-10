## getting started


* docker compose up for postgres container
* uv sync
* uv run fastapi devs

## Purpose is to practice many topics i worked with this year:

  async
  Exception Handling
  Data Modeling
  Controlled Vocabularies
  Docker
  Fast API
  Testing
  JS, React, Next
  celery


- current goals

* endpoints for moods and conjugations
* remove old endpoints
* file folder cleanup
* ? is the response data fitting for a frontend
* ? should i make conjugations take a str and verb instead of id
* output for conjugations doesnt look like how i want



* manual ingestion process
* celery process

* current system up and running
* reorgize folder structure
* create data model
        * SQLAlchemy
        * Alembic
        * Intial database seed
* make sure you are also thinking about controlled vocabulary
* look into local postgres
* update files and readme with next steps
* upload verbs(celery)
    *


! Need some seed data


! Need some endpoints

| Endpoint       | Purpose |
|----------|-----------------|
| GET /languages       | first_singular  |
| GET /verbs        | List available verbs |
| GET /tenses        | List available tenses  |
| GET /exercises/random        | Generate a random exercise   |
| POST /exercises/check        | Check a learner's answer   |
| GET /users/progress        | 	Retrieve learning progress   |


## Project to work on using fast api backend to use conrolled vocabularies and structured data with domain knowlege i am more familar with so can focus on deepening/refreshing programming knowlege across many areass


## Verb Conjugation Practice App


# What will the application do?

* Allow users to practice conjugating verbs by completing excercises


Need to establish standardized categories for grammatical concepts

Tenses

| ID       | Controlled Term | Description     |
|----------|-----------------|-----------------|
| 1        | present         | Present         |
| 2        | preterite       | Simple Past     |
| 3        | imperfect       | Imperfect Past  |
| 4        | future          | Future          |
| 5        | conditional     | Conditonal      |



Grammatical Persons

| ID       | Controlled Term | Spanish Example |
|----------|-----------------|-----------------|
| 1        | first_singular  | yo              |
| 2        | second_singular | tú              |
| 3        | third_singular  | él/ella         |
| 4        | first_plural    | nosostros       |
| 5        | second_plural   | vosotros        |
| 6        | third_plural    | ellos/ellas     |

Verb categories
    Regular
    Irregular
    Reflexive
    Stem-changing


example data

{
  "language": "es",
  "verb": "hablar",
  "tense": "present",
  "mood": "indicative",
  "conjugations": {
    "first_singular": "hablo",
    "second_singular": "hablas",
    "third_singular": "habla",
    "first_plural": "hablamos",
    "second_plural": "habláis",
    "third_plural": "hablan"
  }
}


