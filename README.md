# LexiScan — DFA-Based Lexical Analyzer

An interactive lexical analyzer demonstrating the application
of Deterministic Finite Automata (DFA) in compiler design.

## Features

- Source code tokenization
- Keyword and identifier classification
- Integer and floating-point recognition
- Operator and separator recognition
- Lexical error detection
- Interactive DFA state visualization
- Character-by-character state transitions
- Token statistics and CSV export
- Automated testing using pytest

## Technology Stack

- Python
- Streamlit
- Graphviz
- Pandas
- Pytest

## Installation

    git clone https://github.com/yoshinoGrg/LexiScan.git
    cd LexiScan
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Install Graphviz on Fedora:

    sudo dnf install graphviz

## Run Application

    python -m streamlit run app.py

Open http://localhost:8501

## Run Tests

    python -m pytest tests/ -v

## Academic Project

- Course: Theory of Computation
- Course Code: TOC-301
- Institution: Uttaranchal University
- Department: Computer Science and Engineering

## Limitations

LexiScan supports a simplified C-like language.
It performs lexical analysis, not syntax or semantic analysis.
