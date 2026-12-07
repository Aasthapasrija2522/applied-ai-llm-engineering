def generate_prompt(question, technique):

    if technique == "Zero-shot":
        return question

    elif technique == "One-shot":
        return f"""
Example:
Question: What is DNS?
Answer: DNS converts domain names into IP addresses.

Question: {question}
Answer:
"""

    elif technique == "Few-shot":
        return f"""
Question: What is DNS?
Answer: DNS converts domain names into IP addresses.

Question: What is HTTPS?
Answer: HTTPS enables secure communication.

Question: {question}
Answer:
"""

    elif technique == "Role-based":
        return f"""
Act as an expert software engineer and mentor.
Answer the following question in simple language
with a practical example.

Question: {question}
"""

    elif technique == "Step-by-step":
        return f"""
Answer the following question using clear,
sequential steps.

Question: {question}
"""

    elif technique == "Context-based":
        return f"""
I am a third-year computer science student
with knowledge of Python and basic programming.
Explain according to my knowledge level.

Question: {question}
"""

    elif technique == "Constraint-based":
        return f"""
Answer the following question.

Constraints:
- Maximum 80 words.
- Use simple English.
- Include one example.
- Avoid unnecessary jargon.

Question: {question}
"""

    elif technique == "Structured-output":
        return f"""
Answer the following question using this format:
1. Definition
2. Explanation
3. Example
4. Advantages
5. Limitations

Question: {question}
"""

    elif technique == "Analogy-based":
        return f"""
Explain the following question using a
real-life analogy. Connect the analogy
to the actual concept.

Question: {question}
"""

    elif technique == "Self-refinement":
        return f"""
Answer the following question.
Review your answer for accuracy, clarity
and completeness.
Then provide an improved final answer.

Question: {question}
"""

    else:
        raise ValueError("Invalid prompting technique")




