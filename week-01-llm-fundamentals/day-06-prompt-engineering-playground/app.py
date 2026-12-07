import streamlit as st
import time

from prompts import generate_prompt
from llm import generate_response

st.set_page_config(
    page_title="Prompt Engineering Playground",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Prompt Engineering Playground")

st.write(
    "Experiment with different prompting techniques "
    "and compare their effectiveness."
)

question = st.text_area(
    "Enter your question",
    placeholder="Example: What is JWT authentication?"
)

techniques = [
    "Zero-shot",
    "One-shot",
    "Few-shot",
    "Role-based",
    "Step-by-step",
    "Context-based",
    "Constraint-based",
    "Structured-output",
    "Analogy-based",
    "Self-refinement"
]

selected_techniques = st.multiselect(
    "Select prompting techniques",
    techniques,
    default=["Zero-shot", "Role-based"]
)

if st.button("Generate & Compare"):

    if not question.strip():
        st.warning("Please enter a question.")

    elif not selected_techniques:
        st.warning("Select at least one technique.")

    else:
        results = []

        for technique in selected_techniques:

            prompt = generate_prompt(question, technique)

            try:
                with st.spinner(f"Generating {technique} response..."):

                    start_time = time.perf_counter()

                    response = generate_response(prompt)

                    end_time = time.perf_counter()

                    response_time = round(
                        end_time - start_time, 2
                    )

                    if not response:
                        raise ValueError("Empty response received")

                    word_count = len(response.split())

                    results.append({
                        "technique": technique,
                        "prompt": prompt,
                        "response": response,
                        "time": response_time,
                        "words": word_count
                    })

            except Exception as e:
                st.error(f"{technique} failed: {e}")

        st.session_state["results"] = results

results = st.session_state.get("results", [])

if results:

    st.divider()
    st.header("Response Comparison")

    for i in range(0, len(results), 2):

        cols = st.columns(2)

        for j, result in enumerate(results[i:i+2]):

            with cols[j]:

                st.subheader(result["technique"])

                with st.expander("View Generated Prompt"):
                    st.code(result["prompt"], language="text")

                st.markdown(result["response"])

                st.metric(
                    "Response Time",
                    f'{result["time"]} seconds'
                )

                st.metric(
                    "Word Count",
                    result["words"]
                )

    st.divider()
    st.header("Performance Summary")

    summary = [
        {
            "Technique": result["technique"],
            "Response Time (s)": result["time"],
            "Word Count": result["words"]
        }
        for result in results
    ]

    st.dataframe(summary, use_container_width=True)