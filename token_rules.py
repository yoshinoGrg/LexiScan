KEYWORDS = {
    "int", "float", "double", "char", "void",
    "if", "else", "while", "for", "return",
    "break", "continue", "bool", "true",
    "false", "switch", "case", "default",
    "const", "do"
}

OPERATORS = {
    "+", "-", "*", "/", "%",
    "=", "==", "!=", "<", ">",
    "<=", ">=", "++", "--",
    "&&", "||", "!",
    "+=", "-=", "*=", "/="
}

SEPARATORS = {
    "(", ")", "{", "}",
    "[", "]", ";", ",", ":"
}

TOKEN_PATTERNS = {
    "IDENTIFIER": r"[a-zA-Z_][a-zA-Z0-9_]*",
    "INTEGER": r"[0-9]+",
    "FLOAT": r"[0-9]+\.[0-9]+"
}