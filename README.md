# PathPilot AI 🧭

An AI-powered career development companion that helps students move from career confusion to an actionable learning plan.

## Features
- Student profile onboarding (education, subject-wise academic performance, academic strengths/challenges, interests, skills, experience, goal, available time)
- Academic-profile insights that use marks/grades as context without treating them as fixed limits
- AI-generated career direction and role recommendations
- Personalised skill assessment and skill-gap analysis
- Week-by-week learning roadmap
- Portfolio project recommendations
- Interview and opportunity preparation guidance
- Learning milestone tracker

## Tech stack
- Python
- Streamlit
- Google Gemini API

## Run locally
1. Install Python 3.10 or newer.
2. Clone this repository.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   streamlit run app.py
   ```
5. Enter your Gemini API key in the app. Get one from https://aistudio.google.com/app/apikey

## Security
Never commit your API key. The app asks for it at runtime. Do not paste your key into `app.py`, README, screenshots, or a public GitHub commit.

## Demo video
Add your screen-recording Google Drive link here:
`[Watch the working demo](PASTE_PUBLIC_GOOGLE_DRIVE_LINK_HERE)`

## Limitations of this MVP
- Progress checkboxes are stored only in the active Streamlit session.
- AI-generated advice should be verified against current role requirements and trusted learning resources.
- This is an educational guidance tool, not a job-placement guarantee.
