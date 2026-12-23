from space_fractions.quiz import Question, Quiz, create_questions, score_feedback


def make_two_question_quiz():
    return Quiz(
        [
            Question("1 + 1 = ?", "2", ["1", "3", "4"]),
            Question("2 + 2 = ?", "4", ["2", "3", "5"]),
        ],
        seed=123,
    )


def test_current_options_contain_every_possible_answer():
    quiz = Quiz([Question("Q", "C", ["A", "B", "D"])], seed=42)
    assert sorted(quiz.current_options()) == ["A", "B", "C", "D"]


def test_submit_correct_answer_increments_score():
    quiz = make_two_question_quiz()
    assert quiz.submit_answer("2") is True
    assert quiz.score == 1
    assert quiz.answered is True


def test_submit_wrong_answer_does_not_increment_score():
    quiz = make_two_question_quiz()
    assert quiz.submit_answer("1") is False
    assert quiz.score == 0


def test_duplicate_submit_does_not_change_score():
    quiz = make_two_question_quiz()
    quiz.submit_answer("2")
    quiz.submit_answer("2")
    assert quiz.score == 1


def test_next_question_advances_and_resets_state():
    quiz = make_two_question_quiz()
    quiz.submit_answer("2")
    quiz.next_question()

    assert quiz.current_index == 1
    assert quiz.answered is False
    assert quiz.last_answer_correct is None
    assert quiz.current_question().prompt == "2 + 2 = ?"


def test_next_question_after_last_marks_quiz_finished():
    quiz = make_two_question_quiz()

    quiz.submit_answer("2")
    quiz.next_question()
    quiz.submit_answer("4")
    quiz.next_question()

    assert quiz.is_finished() is True
    assert quiz.current_question() is None


def test_correct_answer_text_is_available():
    quiz = make_two_question_quiz()
    assert quiz.correct_answer() == "2"


def test_score_feedback_perfect():
    assert "perfect" in score_feedback(4, 4).lower()


def test_score_feedback_good():
    message = score_feedback(3, 4).lower()
    assert "great" in message or "good" in message


def test_score_feedback_low():
    message = score_feedback(1, 4).lower()
    assert "keep training" in message or "practice" in message


def test_create_questions_has_questions_and_four_options_each():
    questions = create_questions()
    assert len(questions) >= 5
    for question in questions:
        options = list(question.wrong_answers) + [question.correct_answer]
        assert len(options) == 4
        assert len(set(options)) == 4
