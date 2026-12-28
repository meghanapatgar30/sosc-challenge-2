
import streamlit as st
import ollama
import html

from analyzer import analyze_code
from visualizer import get_list_visualization


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="BugScope",
    page_icon="🔍",
    layout="wide"
)


# ==================================================
# HELPER: HIGHLIGHT PROBLEMATIC LINES
# ==================================================

def display_highlighted_code(source_code, findings):

    lines = source_code.splitlines()

    findings_by_line = {}

    for finding in findings:
        line_number = finding["line"]
        findings_by_line.setdefault(line_number, []).append(finding)

    st.subheader("🔦 Code Line Highlighter")

    st.caption(
        "Red highlights indicate lines flagged by the static analyzer."
    )

    for line_number, line in enumerate(lines, start=1):

        safe_line = html.escape(line)
        matching_findings = findings_by_line.get(line_number, [])

        if matching_findings:

            st.markdown(
                f"""
                <div style="
                    background-color: #4a1717;
                    border-left: 5px solid #ff4b4b;
                    padding: 10px;
                    margin: 4px 0;
                    border-radius: 5px;
                    color: white;
                    font-family: monospace;
                    white-space: pre-wrap;
                ">
                    <strong>⚠️ Line {line_number}</strong><br>
                    {safe_line if safe_line else "&nbsp;"}
                </div>
                """,
                unsafe_allow_html=True
            )

            for finding in matching_findings:
                st.error(finding["message"])

        else:

            st.markdown(
                f"""
                <div style="
                    background-color: #202a35;
                    padding: 10px;
                    margin: 4px 0;
                    border-radius: 5px;
                    color: white;
                    font-family: monospace;
                    white-space: pre-wrap;
                ">
                    <span style="color: #9ca3af;">
                        Line {line_number}
                    </span><br>
                    {safe_line if safe_line else "&nbsp;"}
                </div>
                """,
                unsafe_allow_html=True
            )


# ==================================================
# APPLICATION HEADER
# ==================================================

st.title("🔍 BugScope")

st.subheader("Your Visual Python Debugging Detective")

st.write(
    "Find suspicious code, understand errors, and investigate "
    "Python programs using static analysis, visualizations, and AI."
)

st.divider()


# ==================================================
# CODE INPUT
# ==================================================

st.header("📝 Code Investigation")

python_code = st.text_area(
    "Paste your Python code here:",
    height=300,
    placeholder="numbers = [10, 20, 30]\nprint(numbers[5])"
)

uploaded_file = st.file_uploader(
    "Or upload a Python file (.py):",
    type=["py"]
)


# ==================================================
# INVESTIGATION
# ==================================================

if st.button("🔎 Investigate Code", type="primary"):

    # Get submitted code

    if uploaded_file is not None:

        try:
            code_to_analyze = uploaded_file.getvalue().decode("utf-8")

        except UnicodeDecodeError:
            st.error("The uploaded file is not valid UTF-8 text.")
            st.stop()

    else:
        code_to_analyze = python_code

    if not code_to_analyze.strip():
        st.warning("Please paste code or upload a Python file.")
        st.stop()


    # ==============================================
    # PART 1: STATIC CODE ANALYSIS
    # ==============================================

    st.divider()
    st.header("🧠 Static Code Analysis")

    try:

        static_findings = analyze_code(code_to_analyze)

        if not static_findings:

            st.success(
                "No issues were detected by the current "
                "static analysis rules."
            )

            st.caption(
                "This does not guarantee that your program is bug-free."
            )

        else:

            st.warning(
                f"BugScope detected {len(static_findings)} finding(s)."
            )

            for number, finding in enumerate(
                static_findings,
                start=1
            ):

                with st.expander(
                    f"Finding {number}: "
                    f"{finding['type'].replace('_', ' ').title()} "
                    f"— Line {finding['line']}",
                    expanded=True
                ):

                    st.write("**Severity:**", finding["severity"])

                    st.write("**Explanation:**", finding["message"])

                    if finding["evidence"]:
                        st.write("**Code evidence:**")

                        st.code(
                            finding["evidence"],
                            language="python"
                        )

    except Exception as error:

        st.error("Static analysis could not be completed.")
        st.caption(f"Technical details: {error}")
        static_findings = []


    # ==============================================
    # PART 2: VISUAL CODE INVESTIGATION
    # ==============================================

    st.divider()
    st.header("📊 Visual Code Investigation")

    try:

        visualizations = get_list_visualization(
            code_to_analyze
        )

        if visualizations:

            for item in visualizations:

                st.subheader(f"📋 List: {item['name']}")

                st.write(f"List length: {item['length']}")

                st.write("**Values and their indices:**")

                if item["values"]:

                    columns = st.columns(
                        min(len(item["values"]), 6)
                    )

                    for index, value in enumerate(item["values"]):

                        with columns[index % 6]:

                            st.metric(
                                label=f"Index {index}",
                                value=str(value)
                            )

                else:
                    st.info("This list is empty.")

                st.success(
                    f"Valid indices: {item['valid_indices']}"
                )

                matching_findings = [
                    finding
                    for finding in static_findings
                    if finding["type"] == "index_error"
                    and f"list '{item['name']}'" in finding["message"]
                ]

                if matching_findings:

                    st.error("⚠️ Invalid list access detected!")

                    for finding in matching_findings:

                        st.write(
                            f"Line {finding['line']}: "
                            f"{finding['message']}"
                        )

        else:

            st.info(
                "No simple literal lists were found for visualization."
            )

    except Exception as error:

        st.error("Visualization could not be completed.")
        st.caption(f"Technical details: {error}")


    # ==============================================
    # PART 3: CODE LINE HIGHLIGHTER
    # ==============================================

    st.divider()
    st.header("🔦 Problematic Line Detection")

    display_highlighted_code(
        code_to_analyze,
        static_findings
    )


    # ==============================================
    # PART 4: AI DETECTIVE REPORT
    # ==============================================

    st.divider()
    st.header("🤖 AI Detective Report")

    prompt = f"""
You are BugScope, an evidence-based Python debugging detective.

Investigate only the submitted Python code.

STATIC ANALYZER FINDINGS:
{static_findings}

STRICT RULES:

1. Never invent variables, functions or operations.
2. Do not report division by zero unless division exists.
3. Do not report uninitialized variables if initialized.
4. Every finding must include exact code evidence.
5. Do not claim that you executed the code.
6. Do not invent expected or actual execution results.
7. Separate confirmed errors from possible problems.
8. Do not repeat the same issue unnecessarily.
9. Suggested corrections must solve the actual problem.
10. For a list of length N, valid positive indices are
    0 through N-1.
11. Never suggest index N or N-1 if it is outside
    the valid range.
12. Do not create unrelated issues to fill the report.
13. If a problem is not supported by code evidence,
    do not report it.

Use these sections:

1. Confirmed Issues
2. Possible Issues
3. Evidence from the Code
4. Test Cases
5. Suggested Corrections

If there is only one identifiable issue, focus on it.

PYTHON CODE:

{code_to_analyze}
"""

    try:

        with st.spinner(
            "🕵️ AI Detective is investigating your code..."
        ):

            response = ollama.chat(
                model="qwen2.5-coder:1.5b-instruct",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are BugScope, a careful Python "
                            "debugging assistant for beginners. "
                            "Be accurate and evidence-based."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

        ai_findings = response["message"]["content"]

        st.success("AI investigation completed!")

        st.markdown(ai_findings)

    except Exception as error:

        st.error(
            "Could not connect to the local AI model. "
            "Make sure Ollama is running and the model is installed."
        )

        st.caption(f"Technical details: {error}")


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "BugScope | AI-assisted Python debugging for beginners"
)
