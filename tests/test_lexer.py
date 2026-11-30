
import pytest

from dfa import run_dfa
from lexer import LexicalAnalyzer


@pytest.mark.parametrize(
    "text, token_type, state, accepted",
    [
        ("count1", "IDENTIFIER", "q1", True),
        ("student_name", "IDENTIFIER", "q1", True),
        ("123", "INTEGER", "q2", True),
        ("20.50", "FLOAT", "q4", True),
        ("12.", "INVALID", "q3", False),
        ("123abc", "INVALID", "qd", False),
        ("@", "INVALID", "qd", False),
        ("", "INVALID", "q0", False),
        ("_value", "IDENTIFIER", "q1", True),
        ("1.2.3", "INVALID", "qd", False),
    ]
)
def test_dfa(text, token_type, state, accepted):

    result = run_dfa(text)

    assert result["token_type"] == token_type
    assert result["final_state"] == state
    assert result["accepted"] == accepted


@pytest.mark.parametrize(
    "source, total, errors",
    [
        ("int a = 10;", 5, 0),
        ("float b = 20.5;", 5, 0),
        ("int a = 123abc;", 5, 1),
        ("float b = 12.;", 5, 1),
        ("int c = @;", 5, 1),
        ("a++;", 3, 0),
        ("a >= 10", 3, 0),
        ("// comment", 0, 0),
        ("", 0, 0),
        ("int a = 10;\nfloat b = 20.5;", 10, 0),
    ]
)
def test_lexer(source, total, errors):

    result = LexicalAnalyzer().analyze(source)

    assert result["total_tokens"] == total
    assert result["invalid_tokens"] == errors
    assert result["accepted"] == (errors == 0)


def test_keyword_classification():

    result = LexicalAnalyzer().analyze("int")

    assert result["tokens"][0]["token_type"] == "KEYWORD"


def test_longest_operator():

    result = LexicalAnalyzer().analyze("a >= 10")

    assert result["tokens"][1]["lexeme"] == ">="


def test_line_tracking():

    result = LexicalAnalyzer().analyze("int a;\nfloat b;")

    assert result["tokens"][3]["line"] == 2


def test_column_tracking():

    result = LexicalAnalyzer().analyze("int a = 10;")

    assert result["tokens"][1]["column"] == 5


def test_analyzer_reset():

    lexer = LexicalAnalyzer()

    lexer.analyze("@")

    result = lexer.analyze("int a;")

    assert result["invalid_tokens"] == 0
    assert result["total_tokens"] == 3
