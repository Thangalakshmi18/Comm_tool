from app import app, db
from app.models import Lesson, QuizQuestion


with app.app_context():
    db.drop_all()
    db.create_all()

    lessons = [
        Lesson(
            title="Alphabet",
            content="The English alphabet has 26 letters: A to Z. Each letter has an uppercase and lowercase form."
        ),
        Lesson(
            title="Basic Words",
            content="Words are the building blocks of language. Learn common nouns (dog, apple), verbs (run, eat), and adjectives (happy, red)."
        ),
        Lesson(
            title="Simple Sentences",
            content="A sentence usually follows Subject + Verb + Object. Example: 'She eats apples.'"
        ),
        Lesson(
            title="Tenses",
            content="Tenses show time. Present: 'I eat', Past: 'I ate', Future: 'I will eat'."
        ),
        Lesson(
            title="Parts of Speech",
            content="There are 8 parts of speech: noun, pronoun, verb, adjective, adverb, preposition, conjunction, interjection."
        ),
        Lesson(
            title="Punctuation",
            content="Punctuation marks include period (.), comma (,), question mark (?), exclamation (!), and quotation marks (\"\")."
        ),
        Lesson(
            title="Paragraph Writing",
            content="A paragraph starts with a topic sentence, followed by supporting details and a concluding sentence."
        )
    ]

    db.session.add_all(lessons)
    db.session.commit()

    quizzes = [
        QuizQuestion(lesson_id=1, question="How many letters are in the English alphabet?", options=["24", "25", "26", "27"], correct_answer="26"),
        QuizQuestion(lesson_id=2, question="Which is a verb?", options=["Apple", "Run", "Happy", "Red"], correct_answer="Run"),
        QuizQuestion(lesson_id=3, question="Which is a simple sentence?", options=["She eats apples.", "Eating apples.", "Apples she.", "She."], correct_answer="She eats apples."),
        QuizQuestion(lesson_id=4, question="What is the past tense of 'eat'?", options=["Eat", "Eats", "Eating", "Ate"], correct_answer="Ate"),
        QuizQuestion(lesson_id=5, question="Which is a conjunction?", options=["And", "Dog", "Quickly", "Under"], correct_answer="And"),
        QuizQuestion(lesson_id=6, question="Which punctuation ends a question?", options=[".", ",", "!", "?"], correct_answer="?"),
        QuizQuestion(lesson_id=7, question="What starts a paragraph?", options=["Topic sentence", "Conclusion", "Verb", "Comma"], correct_answer="Topic sentence")
    ]

    db.session.add_all(quizzes)
    db.session.commit()

    print("✅ Grammar lessons and quizzes seeded successfully.")
