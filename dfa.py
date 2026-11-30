import string

LETTERS = set(string.ascii_letters + "_")
DIGITS = set(string.digits)

START_STATE = "q0"
DEAD_STATE = "qd"

ACCEPTING_STATES = {
    "q1": "IDENTIFIER",
    "q2": "INTEGER",
    "q4": "FLOAT"
}


def character_type(char):

    if char in LETTERS:
        return "LETTER"

    if char in DIGITS:
        return "DIGIT"

    if char == ".":
        return "DOT"

    return "OTHER"


TRANSITIONS = {
    "q0": {
        "LETTER": "q1",
        "DIGIT": "q2"
    },

    "q1": {
        "LETTER": "q1",
        "DIGIT": "q1"
    },

    "q2": {
        "DIGIT": "q2",
        "DOT": "q3"
    },

    "q3": {
        "DIGIT": "q4"
    },

    "q4": {
        "DIGIT": "q4"
    },

    "qd": {}
}


def transition(state, char):

    category = character_type(char)

    return TRANSITIONS.get(
        state, {}
    ).get(category, DEAD_STATE)


def run_dfa(text):

    state = START_STATE
    history = []

    for position, char in enumerate(text, 1):

        next_state = transition(state, char)

        history.append({
            "step": position,
            "character": char,
            "input_type": character_type(char),
            "from_state": state,
            "to_state": next_state
        })

        state = next_state

    accepted = state in ACCEPTING_STATES

    return {
        "input": text,
        "accepted": accepted,
        "final_state": state,
        "token_type": ACCEPTING_STATES.get(
            state, "INVALID"
        ),
        "transitions": history
    }


if __name__ == "__main__":

    test_inputs = [
        "count1",
        "student_name",
        "123",
        "20.50",
        "12.",
        "123abc",
        "@"
    ]

    for text in test_inputs:

        result = run_dfa(text)

        print(
            text,
            "->",
            result["token_type"],
            "->",
            result["final_state"],
            "->",
            "Accepted" if result["accepted"]
            else "Rejected"
        )