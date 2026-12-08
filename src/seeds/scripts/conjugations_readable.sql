SELECT
    v.infinitive,
    m.name as mood,
    t.name AS tense,
    p.name AS person,
    n.name AS grammatical_number,
    c.conjugated_form
FROM
    conjugations c
    JOIN verbs v ON c.verb_id = v.id
    JOIN tenses t ON c.tense_id = t.id
    JOIN moods m on t.mood_id = m.id
    JOIN grammatical_persons p ON c.person_id = p.id
    JOIN grammatical_numbers n ON c.number_id = n.id
ORDER BY v.infinitive, p.id, n.id;

SELECT COUNT(*) FROM conjugations;

SELECT 'languages' AS table_name, COUNT(*)
FROM languages
UNION ALL
SELECT 'moods', COUNT(*)
FROM moods
UNION ALL
SELECT 'tenses', COUNT(*)
FROM tenses
UNION ALL
SELECT 'verbs', COUNT(*)
FROM verbs
UNION ALL
SELECT 'conjugations', COUNT(*)
FROM conjugations;