import streamlit as st
import requests
import json

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="PathPilot AI",
    page_icon="🚀",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "career_plan" not in st.session_state:
    st.session_state.career_plan = ""

if "completed_tasks" not in st.session_state:
    st.session_state.completed_tasks = []

if "roadmap_tasks" not in st.session_state:
    st.session_state.roadmap_tasks = []

# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
h1 {
    color: #3157a4;
}
.stButton button {
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- GEMINI API FUNCTION ----------------

def generate_career_plan(api_key, prompt):

    url = "https://generativelanguage.googleapis.com/v1beta/interactions"

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    }

    payload = {
        "model": "gemini-3.8-flash",
        "input": prompt
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=120
        )

        if response.status_code != 200:
            raise RuntimeError(
                f"Gemini API returned {response.status_code}: "
                f"{response.text[:1000]}"
            )

        data = response.json()

        # Read the generated response
        if data.get("output_text"):
            return data["output_text"]

        # Fallback: read text from model output steps
        for step in reversed(data.get("steps", [])):
            if step.get("type") == "model_output":
                text_parts = []

                for item in step.get("content", []):
                    if item.get("type") == "text":
                        text_parts.append(item.get("text", ""))

                if text_parts:
                    return "\n".join(text_parts)

        raise RuntimeError("The API returned no text response.")

    except requests.exceptions.Timeout:
        raise RuntimeError(
            "The request took too long. Please try again."
        )

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Could not connect to Gemini. Check your internet connection."
        )

# ---------------- SIDEBAR ----------------

st.sidebar.title("🚀 PathPilot AI")

st.sidebar.write(
    "Your AI-powered career development companion."
)

page = st.sidebar.radio(
    "Navigate",
    [
        "Career Planner",
        "Progress Tracker",
        "About"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Plan your future. Build your skills. Track your growth.")

# ---------------- CAREER PLANNER ----------------

if page == "Career Planner":

    st.title("🚀 PathPilot AI")
    st.subheader("Build your personalised career roadmap")

    st.write(
        "Tell us about your education, interests and goals. "
        "PathPilot AI will help you explore possible career paths."
    )

    st.markdown("---")

    # API KEY
    api_key = st.text_input(
        "Gemini API Key",
        type="password",
        placeholder="Paste your Gemini API key here",
        help="Your key is used for this request. Do not share it or upload it to GitHub."
    )

    st.markdown("### 🎓 Student Profile")

    with st.form("student_profile_form"):

        col1, col2 = st.columns(2)

        with col1:

            education = st.selectbox(
                "Current education",
                [
                    "Class 10",
                    "Class 11",
                    "Class 12",
                    "Diploma",
                    "Undergraduate",
                    "Postgraduate",
                    "Other"
                ]
            )

            year = st.text_input(
                "Current year / semester",
                placeholder="Example: First year, Semester 1"
            )

            strong_subjects = st.text_input(
                "Subjects you are good at",
                placeholder="Example: Computer Science, English, Physics"
            )

            challenging_subjects = st.text_input(
                "Subjects you find challenging",
                placeholder="Example: Mathematics, Chemistry"
            )

        with col2:

            interests = st.text_area(
                "Your interests",
                placeholder="Example: Artificial Intelligence, robotics, design..."
            )

            skills = st.text_area(
                "Your current skills",
                placeholder="Example: Python, Java, communication, HTML..."
            )

            experience = st.selectbox(
                "Your experience level",
                [
                    "Beginner",
                    "Intermediate",
                    "Advanced"
                ]
            )

        st.markdown("### 📊 Academic Performance")

        marks = st.text_area(
            "Enter your marks or grades (optional)",
            placeholder=(
                "Example:\n"
                "Mathematics: 75/100\n"
                "Physics: 68/100\n"
                "Computer Science: 90/100"
            )
        )

        st.markdown("### 🎯 Career Goals")

        career_goal = st.text_input(
            "What career are you interested in?",
            placeholder="Example: AI Engineer, Data Scientist, or Not sure yet"
        )

        col3, col4 = st.columns(2)

        with col3:
            hours = st.slider(
                "Hours available for learning per week",
                min_value=1,
                max_value=40,
                value=5
            )

        with col4:
            timeline = st.selectbox(
                "Your target timeline",
                [
                    "1 month",
                    "3 months",
                    "6 months",
                    "1 year",
                    "2 years",
                    "Flexible"
                ]
            )

        submitted = st.form_submit_button(
            "✨ Generate My AI Career Plan",
            use_container_width=True
        )

    # ---------------- GENERATE PLAN ----------------

    if submitted:

        if not api_key.strip():
            st.error("Please enter your Gemini API key.")

        elif not interests.strip() and not skills.strip():
            st.error(
                "Please enter at least your interests or current skills."
            )

        else:

            prompt = f"""
You are PathPilot AI, a helpful and practical career guidance assistant.

Create a personalised career development plan using the student's information.

STUDENT PROFILE

Education: {education}
Current year/semester: {year}
Academic marks/grades: {marks}
Strong subjects: {strong_subjects}
Challenging subjects: {challenging_subjects}
Interests: {interests}
Current skills: {skills}
Experience level: {experience}
Career goal: {career_goal}
Available learning hours per week: {hours}
Target timeline: {timeline}

YOUR TASK

Create the following sections:

1. CAREER DIRECTION
Suggest 3 suitable career paths based on the student's interests,
skills and educational background. Explain why each may be worth exploring.

2. ACADEMIC INSIGHTS
Consider the student's marks, strong subjects and challenging subjects.
Explain which academic foundations may be useful for the suggested careers.

Do not reject a career just because of low marks.
Treat academic performance as context, not as a fixed limit.
Suggest practical ways to improve challenging subjects.

3. SKILL ASSESSMENT
Identify the skills the student already has and the important skills
they may need to develop.

4. SKILL GAP ANALYSIS
Create a clear list of missing skills and explain why they matter.

5. PERSONALised LEARNING ROADMAP
Create a realistic week-by-week learning roadmap based on the
student's available hours and target timeline.

Include:
- What to learn
- What to practise
- A small weekly outcome

6. PROJECT RECOMMENDATIONS
Suggest 3 beginner-friendly projects that match the student's interests.
Explain what each project will teach.

7. OPPORTUNITY PREPARATION
Suggest relevant types of internships, competitions, clubs,
certifications or other opportunities to explore.
Do not invent current openings, deadlines or application links.

8. INTERVIEW PREPARATION
Suggest 5 useful questions the student should practise answering.

9. NEXT STEPS
Give 5 specific actions the student can start taking this week.

IMPORTANT GUIDELINES

- Keep the plan realistic for a student.
- Explain technical terms in simple language.
- Do not assume the student already has advanced coding knowledge.
- Do not make career decisions on the student's behalf.
- Consider academic strengths and challenges constructively.
- Use clear headings and bullet points.
- Avoid generic motivational advice.
"""

            with st.spinner(
                "PathPilot AI is analysing your profile and creating your roadmap..."
            ):

                try:

                    result = generate_career_plan(
                        api_key.strip(),
                        prompt
                    )

                    st.session_state.career_plan = result

                    st.success("Your career plan is ready!")

                except Exception as e:

                    st.error(
                        "Could not generate the plan. "
                        "Please check your API key and try again."
                    )

                    st.code(str(e))

    # ---------------- DISPLAY PLAN ----------------

    if st.session_state.career_plan:

        st.markdown("---")
        st.header("🌟 Your Personalised Career Plan")

        st.markdown(st.session_state.career_plan)

        st.download_button(
            label="⬇️ Download Career Plan",
            data=st.session_state.career_plan,
            file_name="PathPilot_Career_Plan.txt",
            mime="text/plain"
        )

# ---------------- PROGRESS TRACKER ----------------

elif page == "Progress Tracker":

    st.title("📈 Progress Tracker")

    st.write(
        "Keep track of the tasks you complete while following your career roadmap."
    )

    st.markdown("---")

    st.subheader("Add a learning task")

    new_task = st.text_input(
        "Enter a task",
        placeholder="Example: Complete Python basics"
    )

    if st.button("Add Task"):

        if new_task.strip():

            if new_task not in st.session_state.roadmap_tasks:
                st.session_state.roadmap_tasks.append(new_task)
                st.success("Task added!")

            else:
                st.warning("This task already exists.")

        else:
            st.warning("Please enter a task first.")

    st.markdown("---")

    st.subheader("Your Tasks")

    if not st.session_state.roadmap_tasks:

        st.info(
            "No tasks added yet. Add your first learning task above."
        )

    else:

        for task in st.session_state.roadmap_tasks:

            is_completed = task in st.session_state.completed_tasks

            checked = st.checkbox(
                task,
                value=is_completed,
                key=f"task_{task}"
            )

            if checked and not is_completed:
                st.session_state.completed_tasks.append(task)

            elif not checked and is_completed:
                st.session_state.completed_tasks.remove(task)

        total = len(st.session_state.roadmap_tasks)
        completed = len(st.session_state.completed_tasks)

        percentage = int((completed / total) * 100) if total else 0

        st.markdown("---")

        st.subheader("Your Progress")

        st.progress(percentage / 100)

        st.write(
            f"**{completed} of {total} tasks completed ({percentage}%).**"
        )

        if percentage == 100:
            st.success("Congratulations! You completed all your tasks.")

        if st.button("Reset All Tasks"):

            st.session_state.roadmap_tasks = []
            st.session_state.completed_tasks = []

            st.rerun()

    st.caption(
        "Note: Progress is stored for the current app session. "
        "It may reset when the app restarts."
    )

# ---------------- ABOUT PAGE ----------------

elif page == "About":

    st.title("💡 About PathPilot AI")

    st.write(
        """
        **PathPilot AI** is an AI-powered career development platform
        designed to help students make informed decisions about their future.

        Students often struggle to understand which career path suits
        their interests, what skills they need and how to begin learning.

        PathPilot AI aims to make this process simpler through
        personalised AI-generated guidance.
        """
    )

    st.markdown("---")

    st.subheader("✨ Key Features")

    st.markdown("""
    - 🎓 Student profile and academic analysis
    - 🧭 Personalised career recommendations
    - 📊 Skill assessment and skill-gap analysis
    - 🗺️ Week-by-week learning roadmap
    - 💻 Project recommendations
    - 🎯 Interview preparation
    - 📈 Learning progress tracker
    """)

    st.markdown("---")

    st.subheader("🛠️ Technology Stack")

    st.write("""
    - Python
    - Streamlit
    - Google Gemini API
    """)

    st.markdown("---")

    st.caption("PathPilot AI | Your journey, your direction.")