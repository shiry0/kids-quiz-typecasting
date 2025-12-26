import streamlit as st

# Page configuration
st.set_page_config(page_title="Type Casting Quiz for Kids", page_icon="🔄", layout="centered")

# Initialize session state
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'question_index' not in st.session_state:
    st.session_state.question_index = 0
if 'quiz_complete' not in st.session_state:
    st.session_state.quiz_complete = False
if 'answered' not in st.session_state:
    st.session_state.answered = False

# Quiz questions
questions = [
    {
        "question": "What does type casting mean?",
        "options": ["Throwing away data", "Converting one datatype to another", "Making a type error",
                    "Creating a new variable"],
        "correct": 1,
        "explanation": "Type casting is like transforming data from one shape to another!"
    },
    {
        "question": "What will int('25') give you?",
        "options": ["'25' (string)", "25 (integer)", "25.0 (float)", "Error"],
        "correct": 1,
        "explanation": "int() converts the string '25' into the number 25!"
    },
    {
        "question": "What will str(100) give you?",
        "options": ["100 (integer)", "'100' (string)", "100.0 (float)", "Error"],
        "correct": 1,
        "explanation": "str() converts the number 100 into the text '100'!"
    },
    {
        "question": "What will float('3.14') give you?",
        "options": ["'3.14' (string)", "3 (integer)", "3.14 (float)", "Error"],
        "correct": 2,
        "explanation": "float() converts the string '3.14' into a decimal number 3.14!"
    },
    {
        "question": "What happens with int(5.9)?",
        "options": ["6", "5", "5.9", "Error"],
        "correct": 1,
        "explanation": "int() removes the decimal part, keeping only the whole number 5!"
    },
    {
        "question": "What will str(True) give you?",
        "options": ["1", "True", "'True' (string)", "Error"],
        "correct": 2,
        "explanation": "str() converts the boolean True into the text 'True'!"
    },
    {
        "question": "Can you do int('Hello')?",
        "options": ["Yes, it gives 0", "Yes, it gives Hello", "No, it gives an error", "Yes, it gives 5"],
        "correct": 2,
        "explanation": "You can't convert text like 'Hello' to a number - it causes an error!"
    },
    {
        "question": "What is float(10)?",
        "options": ["10", "10.0", "'10'", "Error"],
        "correct": 1,
        "explanation": "float() converts the integer 10 into the decimal 10.0!"
    },
    {
        "question": "What will int('42.5') give you?",
        "options": ["42", "42.5", "43", "Error"],
        "correct": 3,
        "explanation": "int() can't directly convert a string with decimals - you need float() first!"
    },
    {
        "question": "What does bool(0) return?",
        "options": ["True", "False", "0", "Error"],
        "correct": 1,
        "explanation": "0 is considered False in Python, all other numbers are True!"
    }
]

# Title and header
st.title("🔄 Type Casting Quiz for Kids!")
st.markdown("### Learn How to Transform Datatypes")

# Progress bar
if not st.session_state.quiz_complete:
    progress = st.session_state.question_index / len(questions)
    st.progress(progress)
    st.write(f"Question {st.session_state.question_index + 1} of {len(questions)}")

# Quiz logic
if not st.session_state.quiz_complete:
    current_q = questions[st.session_state.question_index]

    st.markdown(f"## {current_q['question']}")
    st.write("")

    # Display options
    selected = st.radio(
        "Choose your answer:",
        current_q['options'],
        key=f"q_{st.session_state.question_index}"
    )

    st.write("")

    if not st.session_state.answered:
        # Show Submit button
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("Submit Answer", type="primary", use_container_width=True):
                selected_index = current_q['options'].index(selected)

                if selected_index == current_q['correct']:
                    st.session_state.feedback = "correct"
                    st.session_state.score += 1
                else:
                    st.session_state.feedback = "incorrect"

                st.session_state.answered = True
                st.rerun()

    # Show feedback and next button after submission
    if st.session_state.answered:
        if st.session_state.feedback == "correct":
            st.success("🎉 Correct! Well done!")
        else:
            st.error(f"❌ Oops! The correct answer is: {current_q['options'][current_q['correct']]}")

        st.info(f"💡 {current_q['explanation']}")

        st.write("")
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.session_state.question_index < len(questions) - 1:
                if st.button("Next Question ➡️", type="primary", use_container_width=True):
                    st.session_state.question_index += 1
                    st.session_state.answered = False
                    st.rerun()
            else:
                if st.button("See Results 🎯", type="primary", use_container_width=True):
                    st.session_state.quiz_complete = True
                    st.rerun()

else:
    # Quiz complete - show results
    st.balloons()
    st.markdown("## 🎊 Quiz Complete!")

    score_percentage = (st.session_state.score / len(questions)) * 100

    st.metric("Your Score", f"{st.session_state.score}/{len(questions)}", f"{score_percentage:.0f}%")

    if score_percentage == 100:
        st.success("🌟 Perfect Score! You're a type casting wizard!")
    elif score_percentage >= 75:
        st.success("🎉 Great job! You understand type casting well!")
    elif score_percentage >= 50:
        st.info("👍 Good effort! Keep practicing type casting!")
    else:
        st.warning("💪 Keep learning! Type casting takes practice!")

    st.write("")
    if st.button("🔄 Try Again", type="primary", use_container_width=True):
        st.session_state.score = 0
        st.session_state.question_index = 0
        st.session_state.quiz_complete = False
        st.session_state.answered = False
        st.rerun()

# Sidebar with tips
with st.sidebar:
    st.markdown("### 📚 Type Casting Guide")
    st.markdown("""
    **Common Conversions:**

    🔢 **int()** - To Integer
    - `int('25')` → 25
    - `int(5.9)` → 5
    - `int(True)` → 1

    📝 **str()** - To String
    - `str(100)` → '100'
    - `str(3.14)` → '3.14'
    - `str(True)` → 'True'

    ⚡ **float()** - To Decimal
    - `float('3.14')` → 3.14
    - `float(10)` → 10.0
    - `float(True)` → 1.0

    ✅ **bool()** - To True/False
    - `bool(1)` → True
    - `bool(0)` → False
    - `bool('Hi')` → True
    """)

    st.markdown("---")
    st.markdown("### 🎯 Current Score")
    st.write(f"✨ {st.session_state.score} correct answers")

    st.markdown("---")
    st.markdown("### 💡 Remember!")
    st.write("Type casting is like a shape-shifter - it changes data from one form to another!")