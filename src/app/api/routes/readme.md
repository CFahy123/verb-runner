## endpoint overview

GET /languages
	List available languages

GET /verbs
    List available verbs

GET /tenses
    List available tenses

GET /exercises/random
	Generate a random exercise

POST /exercises/check
	Check a learner's answer

GET /users/progress

Retrieve learning progress
5. The database structure I'd recommend

Once the application grows beyond a prototype, I'd use PostgreSQL.

A possible relational structure:
What is Data Modeling? | Qlik


Table

What it stores

languages
    Available languages

verbs
	Infinitives and verb metadata

tenses
	Controlled tense vocabulary

moods
	Indicative, subjunctive, imperative

persons
	Grammatical persons

conjugations
	Actual conjugated forms

users
	Learners

exercise_attempts


Answers and results

This structure also makes it possible to introduce French, German, Italian, etc., without redesigning the entire application.
6. One particularly important design decision

I would distinguish between two things:

A. The linguistic knowledge base

This is your authoritative data:

    What is the infinitive?

    What is its conjugation?

    Which tense does it belong to?

    Is it irregular?

    Are there regional variations?

B. The learning engine

This is responsible for:

    Generating exercises.

    Selecting appropriate difficulty levels.

    Checking answers.

    Tracking mistakes.

    Repeating difficult conjugations.

    Adapting exercises to learner performance.

Keeping these separate is a very useful architectural decision.
7. Let's define the first version of your app

Before designing the database and API in detail, I'd like to establish one important thing: how ambitious should the initial version be?

1. Which language should we start with?
Spanish
French
German
Italian
Multiple languages from the beginning

2. What should the initial scope be?
One language, but designed for more
Multiple languages from the beginning

3. How should users practice?
Fill in the missing conjugation
Multiple-choice questions
Translate sentences
A combination of all three

4. Preferred database?
PostgreSQL
SQLite for the prototype
Not decided yet

My suggestion is to start with the linguistic data model. If we get the controlled vocabularies and conjugation relationships right, building the FastAPI endpoints and learning engine will be much easier.
