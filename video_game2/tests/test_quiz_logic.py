from quiz_logic import Question, SpaceFractionsGame


def sample_questions():
    return [
        Question("Q1", ["a", "b", "c"], "a"),
        Question("Q2", ["x", "y", "z"], "z"),
    ]


def test_start_resets_game():
    game = SpaceFractionsGame(sample_questions())
    assert game.submit_answer("a") is True
    game.next_question()
    game.start()

    assert game.score == 0
    assert game.current_index == 0
    assert game.current_question.prompt == "Q1"
    assert game.answered is False


def test_correct_answer_scores_once():
    game = SpaceFractionsGame(sample_questions())

    assert game.submit_answer("a") is True
    assert game.score == 1

    # A second submit on the same question must not change the score.
    assert game.submit_answer("a") is None
    assert game.score == 1


def test_wrong_answer_does_not_score():
    game = SpaceFractionsGame(sample_questions())

    assert game.submit_answer("b") is False
    assert game.score == 0


def test_next_question_advances_and_resets_answered():
    game = SpaceFractionsGame(sample_questions())
    game.submit_answer("a")
    game.next_question()

    assert game.current_index == 1
    assert game.current_question.prompt == "Q2"
    assert game.answered is False


def test_game_finishes_after_last_question():
    game = SpaceFractionsGame(sample_questions())

    game.next_question()
    game.next_question()

    assert game.is_finished() is True
    assert game.current_question is None


def test_options_are_shuffled_copy_with_all_choices():
    game = SpaceFractionsGame(sample_questions())
    question = game.current_question

    assert sorted(question.options) == ["a", "b", "c"]
    assert question.correct_answer == "a"


def test_default_questions_are_available():
    game = SpaceFractionsGame()

    assert len(game.questions) >= 5
    assert game.current_question is not None
