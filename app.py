
import streamlit as st
import pandas as pd

from lexer import LexicalAnalyzer
from dfa import run_dfa
from visualization import create_dfa_graph


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="LexiScan",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0d1117;
    color: #e6edf3;
}

[data-testid="stSidebar"] {
    background-color: #161b22;
}

[data-testid="stMetric"] {
    background-color: #161b22;
    border: 1px solid #30363d;
    padding: 20px;
    border-radius: 12px;
}

.stTextArea textarea {
    background-color: #161b22;
    color: #e6edf3;
    font-family: monospace;
    font-size: 15px;
    border-radius: 10px;
}

.stButton > button {
    border-radius: 8px;
    font-weight: 600;
}

h1, h2, h3 {
    color: #e6edf3;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------
# SAMPLE PROGRAMS
# -----------------------------------

SAMPLES = {

    "Valid Program": """int main() {
    int a = 10;
    float b = 20.5;

    if (a >= 5) {
        return a;
    }
}""",

    "Invalid Program": """int a = 123abc;
float b = 12.;
int c = @;""",

    "Operators": """int a = 10;
a++;
a += 5;

if (a >= 10 && a != 20) {
    a--;
}""",

    "Identifiers": """int student_name = 10;
int count1 = 20;
float average_marks = 85.5;""",

    "Empty Editor": ""
}


# -----------------------------------
# SESSION STATE
# -----------------------------------

if "source_code" not in st.session_state:
    st.session_state.source_code = SAMPLES["Valid Program"]

if "result" not in st.session_state:
    st.session_state.result = None

if "dfa_input" not in st.session_state:
    st.session_state.dfa_input = "20.5"

if "dfa_step" not in st.session_state:
    st.session_state.dfa_step = 0


# -----------------------------------
# SIDEBAR
# -----------------------------------

with st.sidebar:

    st.title("🔍 LexiScan")

    st.caption("Theory of Computation Project")

    st.divider()

    st.subheader("Sample Programs")

    selected_sample = st.selectbox(
        "Select a program",
        list(SAMPLES.keys())
    )

    if st.button(
        "Load Sample",
        width='stretch'
    ):
        st.session_state.source_code = (
            SAMPLES[selected_sample]
        )

        st.session_state.result = None

    if st.button(
        "Clear Editor",
        width='stretch'
    ):
        st.session_state.source_code = ""
        st.session_state.result = None

    st.divider()

    st.subheader("TOC Concepts")

    st.markdown("""
    - Deterministic Finite Automata
    - Regular Expressions
    - Regular Languages
    - Transition Functions
    - Accepting States
    - Dead States
    """)

    st.divider()

    st.caption("LexiScan v1.0")
    st.caption("B.Tech CSE | TOC Project")


# -----------------------------------
# MAIN HEADER
# -----------------------------------

st.title("LexiScan")

st.markdown(
    "### DFA-Based Lexical Analysis in Compilers"
)

st.caption(
    "Source code tokenization, lexical validation "
    "and interactive finite automata visualization."
)

st.divider()


# -----------------------------------
# SOURCE CODE EDITOR
# -----------------------------------

st.subheader("Source Code Editor")

source_code = st.text_area(
    "Enter C-like source code",
    key="source_code",
    height=280
)

if st.button(
    "▶ Analyze Source Code",
    type="primary",
    width='stretch'
):

    if not source_code.strip():

        st.session_state.result = None
        st.warning("Please enter source code.")

    else:

        lexer = LexicalAnalyzer()

        st.session_state.result = (
            lexer.analyze(source_code)
        )


# -----------------------------------
# ANALYSIS RESULTS
# -----------------------------------

result = st.session_state.result

if result is not None:

    st.divider()

    st.subheader("Analysis Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Tokens",
        result["total_tokens"]
    )

    col2.metric(
        "Valid Tokens",
        result["valid_tokens"]
    )

    col3.metric(
        "Lexical Errors",
        result["invalid_tokens"]
    )

    total = result["total_tokens"]

    acceptance_rate = (
        result["valid_tokens"] / total * 100
        if total > 0 else 0
    )

    col4.metric(
        "Valid Token Rate",
        f"{acceptance_rate:.1f}%"
    )

    if result["accepted"]:
        st.success(
            "ACCEPTED: No lexical errors detected."
        )

    else:
        st.error(
            "REJECTED: Lexical errors detected."
        )

    token_tab, error_tab, stats_tab = st.tabs([
        "Token Stream",
        "Lexical Errors",
        "Token Statistics"
    ])

    # TOKEN TABLE

    with token_tab:

        if result["tokens"]:

            df = pd.DataFrame(result["tokens"])

            display_df = df.drop(
                columns=["transitions"]
            )

            display_df.index += 1

            st.dataframe(
                display_df,
                width='stretch'
            )

            st.download_button(
                label="Download Token Report (CSV)",
                data=display_df.to_csv(index=False),
                file_name="lexiscan_tokens.csv",
                mime="text/csv"
            )

            st.subheader("Token Transition History")

            selected_index = st.selectbox(
                "Select a token",
                options=range(len(result["tokens"])),
                format_func=lambda i: (
                    f"{i + 1}. "
                    f"{result['tokens'][i]['lexeme']} "
                    f"({result['tokens'][i]['token_type']})"
                )
            )

            selected_token = (
                result["tokens"][selected_index]
            )

            if selected_token["transitions"]:

                st.dataframe(
                    pd.DataFrame(
                        selected_token["transitions"]
                    ),
                    width='stretch'
                )

                final_state = (
                    selected_token["transitions"][-1]
                    ["to_state"]
                )

                st.graphviz_chart(
                    create_dfa_graph(final_state)
                )

            else:

                st.info(
                    "This token is recognized using "
                    "the operator or separator table."
                )

        else:
            st.info("No tokens detected.")

    # ERROR TABLE

    with error_tab:

        if result["errors"]:

            for error in result["errors"]:

                st.error(
                    f"Invalid token: "
                    f"{error['lexeme']} | "
                    f"Line: {error['line']} | "
                    f"Column: {error['column']}"
                )

        else:

            st.success("No lexical errors found.")

    # STATISTICS

    with stats_tab:

        if result["tokens"]:

            token_df = pd.DataFrame(
                result["tokens"]
            )

            counts = (
                token_df["token_type"]
                .value_counts()
                .rename_axis("Token Type")
                .reset_index(name="Count")
            )

            st.bar_chart(
                counts.set_index("Token Type")
            )

            st.dataframe(
                counts,
                width='stretch'
            )

        else:
            st.info("No token statistics available.")


# -----------------------------------
# INTERACTIVE DFA SIMULATOR
# -----------------------------------

st.divider()

st.header("Interactive DFA Simulator")

st.caption(
    "Observe character-by-character transitions "
    "for identifiers and numeric literals."
)


def reset_dfa():
    st.session_state.dfa_step = 0


dfa_input = st.text_input(
    "Enter a token",
    key="dfa_input",
    on_change=reset_dfa
)

dfa_result = run_dfa(dfa_input)

history = dfa_result["transitions"]

total_steps = len(history)

step = min(
    st.session_state.dfa_step,
    total_steps
)

current_state = (
    "q0"
    if step == 0
    else history[step - 1]["to_state"]
)


# SIMULATOR CONTROLS

previous, next_step, reset = st.columns(3)

if previous.button(
    "← Previous State",
    disabled=step == 0,
    width='stretch'
):

    st.session_state.dfa_step = step - 1
    st.rerun()

if next_step.button(
    "Next State →",
    disabled=step >= total_steps,
    width='stretch'
):

    st.session_state.dfa_step = step + 1
    st.rerun()

if reset.button(
    "Reset DFA",
    width='stretch'
):

    st.session_state.dfa_step = 0
    st.rerun()


# PROGRESS

st.progress(
    step / total_steps
    if total_steps > 0 else 0
)

left, right = st.columns(2)

left.metric("Current State", current_state)

right.metric(
    "Characters Processed",
    f"{step}/{total_steps}"
)


# CHARACTER VISUALIZATION

character_html = ""

from html import escape

for i, char in enumerate(dfa_input):

    background = (
        "#15803d" if i < step
        else "#1d4ed8" if i == step
        else "#1e293b"
    )

    character_html += f"""
    <span style="
        display:inline-block;
        padding:12px 16px;
        margin:4px;
        border-radius:8px;
        background:{background};
        color:white;
        font-family:monospace;
        font-size:20px;
    ">{escape(char)}</span>
    """

st.markdown(
    character_html,
    unsafe_allow_html=True
)


# STATE DIAGRAM

st.graphviz_chart(
    create_dfa_graph(current_state)
)


# TRANSITION TABLE

st.subheader("State Transition History")

if step > 0:

    st.dataframe(
        pd.DataFrame(history[:step]),
        width='stretch'
    )

else:

    st.info(
        "Click Next State to begin DFA processing."
    )


# FINAL DFA RESULT

if step == total_steps:

    if dfa_result["accepted"]:

        st.success(
            f"ACCEPTED | "
            f"Final State: {current_state} | "
            f"Pattern: {dfa_result['token_type']}"
        )

    else:

        st.error(
            f"REJECTED | "
            f"Final State: {current_state}"
        )


# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.caption(
    "LexiScan — Theory of Computation Project | "
    "DFA-Based Lexical Analyzer"
)
