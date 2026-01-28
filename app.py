import streamlit as st
class GeneratorAgent:
    def generate_content(self, input_data):
        grade = input_data.get("grade")
        topic = input_data.get("topic")
        subject = input_data.get("subject", "Mathematics")
        explanations = {
            "Mathematics": {
                "Types of angles": (
                    f"In Grade {grade}, {topic} help us understand shapes. "
                    "Angles include acute, right, and obtuse angles."
                ),
                "Types of triangles": (
                    f"In Grade {grade}, {topic} are different shapes based on sides and angles. "
                    "They include equilateral, isosceles, and scalene triangles."
                )
            },
            "Science": {
                "Plants": (
                    f"In Grade {grade}, plants grow and have roots, stems, and leaves."
                ),
                "Photosynthesis": (
                    f"In Grade {grade}, photosynthesis explains how plants make food using sunlight."
                )
            },
            "English": {
                "Active and Passive Voice": (
                    f"In Grade {grade}, this topic explains active and passive sentences."
                )
            }
        }
        explanation = explanations.get(subject, {}).get(topic, "Topic explanation not available.")
        mcqs = []
        if subject == "Mathematics" and "angles" in topic.lower():
            mcqs = [
                {
                    "question": "What is an obtuse angle?",
                    "options": ["Less than 90°", "Exactly 90°", "More than 90°", "Less than 45°"],
                    "answer": "C"
                }
            ]
        elif subject == "Science" and "plants" in topic.lower():
            mcqs = [
                {
                    "question": "Which part of the plant makes food?",
                    "options": ["Root", "Stem", "Leaf", "Flower"],
                    "answer": "C"
                }
            ]
        elif subject == "English":
            mcqs = [
                {
                    "question": "Which sentence is in active voice?",
                    "options": [
                        "The cake was eaten by the boy.",
                        "The boy ate the cake.",
                        "The cake is eaten.",
                        "Eating cake."
                    ],
                    "answer": "B"
                }
            ]
        return {
            "explanation": explanation,
            "mcqs": mcqs
        }
class ReviewerAgent:
    def evaluate_content(self, content):
        feedback = []
        status = "pass"
        explanation = content.get("explanation", "")
        if len(explanation) > 250:
            feedback.append("Explanation is too lengthy.")
            status = "fail"
        if not content.get("mcqs"):
            feedback.append("No MCQs provided.")
            status = "fail"
        for idx, mcq in enumerate(content.get("mcqs", []), start=1):
            if mcq.get("answer") not in ["A", "B", "C", "D"]:
                feedback.append(f"MCQ {idx} has an invalid answer choice.")
                status = "fail"
        return {
            "status": status,
            "feedback": feedback
        }
subject = st.selectbox("Select Subject", ["Mathematics", "Science", "English"])
grade = st.selectbox("Select Grade", [1, 2, 3, 4, 5, 6])
topics_map = {
    "Mathematics": ["Types of angles", "Types of triangles"],
    "Science": ["Plants", "Photosynthesis"],
    "English": ["Active and Passive Voice"]
}
topic = st.selectbox("Select Topic", topics_map[subject])
if st.button("Run Agent Pipeline"):
    input_data = {
        "grade": grade,
        "topic": topic,
        "subject": subject
    }
    generator = GeneratorAgent()
    reviewer = ReviewerAgent()
    gen_output = generator.generate_content(input_data)
    review_output = reviewer.evaluate_content(gen_output)
    st.subheader("Reviewer Feedback")
    st.json(review_output)
    if review_output["status"] == "fail":
        st.subheader("Refined Output")
        gen_output["explanation"] = gen_output["explanation"][:200]
        st.json(gen_output)
