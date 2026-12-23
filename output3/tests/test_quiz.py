import pytest

from space_fractions.quiz import FractionQuiz, Question, create_default_questions


def make_quiz():
    questions = [
        Question("1/2 + 1/2 = ?", ["1/4", "1", "2/4", "2"], 1),
        Question("1/3 + 1/3 = ?", ["1/6", "2/6", "2/3", "1/3"], 2),
    ]
    return FractionQuiz(questions)


def test_default_questions_are_loaded():
    quiz = FractionQuiz()
    assert quiz.total_questions == 10
    assert quiz.question_number == 1
    assert not quiz.finished


def test_correct_answer_increments_score_and_advances():
    quiz = make_quiz()
    assert quiz.current_question.prompt == "1/2 + 1/2 = ?"

    result = quiz.answer(1)

    assert result is True
    assert quiz.score == 1
    assert quiz.question_number == 2


def test_incorrect_answer_does_not_increment_score():
    quiz = make_quiz()
    result = quiz.answer(0)

    assert result is False
    assert quiz.score == 0


def test_quiz_finishes_after_last_answer():
    quiz = make_quiz()
    quiz.answer(1)
    quiz.answer(2)

    assert quiz.finished is True
    assert quiz.score == 2
    assert quiz.question_number == 3


def test_answer_when_finished_raises():
    quiz = make_quiz()
    quiz.answer(1)
    quiz.answer(2)

    with pytest.raises(ValueError):
        quiz.answer(1)


def test_answer_out_of_range_raises():
    quiz = make_quiz()

    with pytest.raises(ValueError):
        quiz.answer(99)


def test_restart_resets_quiz():
    quiz = make_quiz()
    quiz.answer(1)
    quiz.answer(0)

    quiz.restart()

    assert quiz.score == 0
    assert quiz.question_number == 1
    assert not quiz.finished
    assert quiz.current_question.prompt == "1/2 + 1/2 = ?"


def test_question_rejects_invalid_correct_index():
    with pytest.raises(ValueError):
        Question("Bad question", ["a", "b"], 5)


def test_create_default_questions_returns_questions():
    questions = create_default_questions()
    assert len(questions) == 10
    for question in questions:
        assert question.prompt
        assert question.choices
        assert 0 <= question.correct_index < len(question.choices)
