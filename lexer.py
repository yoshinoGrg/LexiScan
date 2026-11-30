
from dfa import run_dfa, LETTERS, DIGITS
from token_rules import KEYWORDS, OPERATORS, SEPARATORS


class LexicalAnalyzer:

    def __init__(self):
        self.tokens = []
        self.errors = []

    def add_token(self, lexeme, token_type,
                  line, column, trace=None):

        token = {
            "lexeme": lexeme,
            "token_type": token_type,
            "line": line,
            "column": column,
            "status": (
                "Rejected"
                if token_type == "INVALID"
                else "Accepted"
            ),
            "transitions": trace or []
        }

        self.tokens.append(token)

        if token_type == "INVALID":
            self.errors.append(token)

    def analyze(self, source_code):

        self.tokens = []
        self.errors = []

        i = 0
        line = 1
        column = 1

        while i < len(source_code):

            char = source_code[i]

            # Handle new lines
            if char == "\n":
                line += 1
                column = 1
                i += 1
                continue

            # Ignore whitespace
            if char.isspace():
                i += 1
                column += 1
                continue

            start = i
            start_column = column

            # Ignore single-line comments
            if source_code.startswith("//", i):

                while (
                    i < len(source_code)
                    and source_code[i] != "\n"
                ):
                    i += 1
                    column += 1

                continue

            # Recognize identifiers and keywords
            if char in LETTERS:

                while (
                    i < len(source_code)
                    and (
                        source_code[i] in LETTERS
                        or source_code[i] in DIGITS
                    )
                ):
                    i += 1

                lexeme = source_code[start:i]
                result = run_dfa(lexeme)

                token_type = (
                    "KEYWORD"
                    if lexeme in KEYWORDS
                    else result["token_type"]
                )

                self.add_token(
                    lexeme,
                    token_type,
                    line,
                    start_column,
                    result["transitions"]
                )

                column += len(lexeme)
                continue

            # Recognize integers and decimal numbers
            if char in DIGITS:

                while (
                    i < len(source_code)
                    and (
                        source_code[i] in DIGITS
                        or source_code[i] in LETTERS
                        or source_code[i] == "."
                    )
                ):
                    i += 1

                lexeme = source_code[start:i]
                result = run_dfa(lexeme)

                self.add_token(
                    lexeme,
                    result["token_type"],
                    line,
                    start_column,
                    result["transitions"]
                )

                column += len(lexeme)
                continue

            # Recognize two-character operators
            two_chars = source_code[i:i + 2]

            if len(two_chars) == 2 and two_chars in OPERATORS:

                self.add_token(
                    two_chars,
                    "OPERATOR",
                    line,
                    column
                )

                i += 2
                column += 2
                continue

            # Recognize single-character operators
            if char in OPERATORS:

                self.add_token(
                    char,
                    "OPERATOR",
                    line,
                    column
                )

                i += 1
                column += 1
                continue

            # Recognize separators
            if char in SEPARATORS:

                self.add_token(
                    char,
                    "SEPARATOR",
                    line,
                    column
                )

                i += 1
                column += 1
                continue

            # Handle invalid characters
            result = run_dfa(char)

            self.add_token(
                char,
                "INVALID",
                line,
                column,
                result["transitions"]
            )

            i += 1
            column += 1

        return {
            "tokens": self.tokens,
            "errors": self.errors,
            "total_tokens": len(self.tokens),
            "valid_tokens": (
                len(self.tokens) - len(self.errors)
            ),
            "invalid_tokens": len(self.errors),
            "accepted": len(self.errors) == 0
        }


if __name__ == "__main__":

    source_code = """
int main() {
    int a = 10;
    float b = 20.5;
    if (a >= 5) {
        return a;
    }
}
"""

    lexer = LexicalAnalyzer()
    result = lexer.analyze(source_code)

    print("\nLEXISCAN - LEXICAL ANALYZER")
    print("=" * 75)

    print(
        f"{'LEXEME':<15}"
        f"{'TOKEN TYPE':<15}"
        f"{'LINE':<8}"
        f"{'COLUMN':<10}"
        f"{'STATUS':<12}"
    )

    print("-" * 75)

    for token in result["tokens"]:

        print(
            f"{token['lexeme']:<15}"
            f"{token['token_type']:<15}"
            f"{token['line']:<8}"
            f"{token['column']:<10}"
            f"{token['status']:<12}"
        )

    print("=" * 75)

    print("Total Tokens:", result["total_tokens"])
    print("Valid Tokens:", result["valid_tokens"])
    print("Invalid Tokens:", result["invalid_tokens"])

    print(
        "Final Result:",
        "ACCEPTED" if result["accepted"]
        else "REJECTED"
    )
