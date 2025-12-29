# app.py
"""
Enhanced AI Career Recommendation Tool v2
Author: Your Name
Description: Fully offline Streamlit app to recommend careers with interactive color-coded cards,
fit scores, career descriptions, and downloadable user profiles. Supports expanded skill list and
free-form skill input.
"""

import streamlit as st
import pandas as pd
import math

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Career Recommendation Tool",
    layout="wide",
    page_icon="💼"
)

# ---------------- SIDEBAR INPUTS ----------------
st.sidebar.title("💡 Career Profile Inputs")

# Expanded fixed skill list
predefined_skills = [
    "Programming", "Data Analysis", "Machine Learning", "AI/ML Engineering", "Web Development",
    "Mobile App Development", "UI/UX Design", "Graphic Design", "Marketing", "Digital Marketing",
    "Content Writing", "Technical Writing", "Project Management", "Leadership", "Team Management",
    "Problem Solving", "Mathematics", "Science", "Communication", "Creativity", "Networking",
    "Cloud Computing", "Cybersecurity", "Database Management", "DevOps", "Finance", "Research",
    "Sales", "Customer Support"
]

skills_select = st.sidebar.multiselect(
    "Select your skills/interests:",
    predefined_skills
)

# Optional free-form skills
free_skills_input = st.sidebar.text_input(
    "Or enter additional skills (comma-separated):"
)
free_skills = [s.strip() for s in free_skills_input.split(",") if s.strip()]

# Combine all skills
skills = skills_select + free_skills

personality = st.sidebar.selectbox(
    "Personality type:",
    ["Analytical", "Creative", "Communicative", "Leadership"]
)

environment = st.sidebar.selectbox(
    "Preferred work environment:",
    ["Office", "Remote", "Hybrid", "Field Work"]
)

work_hours = st.sidebar.selectbox(
    "Preferred work hours:",
    ["Flexible", "Fixed", "Long Hours"]
)

st.sidebar.markdown("---")
get_recommendation = st.sidebar.button("🔍 Recommend Careers")

# ---------------- CAREER DESCRIPTIONS ----------------
career_info = {
    "Data Scientist": {"desc": "Analyze data, build ML models, generate insights.", "salary": "₹8-12 LPA"},
    "AI/ML Engineer": {"desc": "Develop AI applications and machine learning models.", "salary": "₹10-15 LPA"},
    "Software Developer": {"desc": "Develop software applications and maintain systems.", "salary": "₹5-10 LPA"},
    "Game Developer": {"desc": "Design and develop interactive games.", "salary": "₹4-8 LPA"},
    "UI/UX Designer": {"desc": "Design user interfaces and enhance user experience.", "salary": "₹4-8 LPA"},
    "Graphic Designer": {"desc": "Create visual content for marketing and branding.", "salary": "₹3-6 LPA"},
    "Content Strategist": {"desc": "Plan and create content to drive engagement.", "salary": "₹4-8 LPA"},
    "Digital Marketing Specialist": {"desc": "Manage digital marketing campaigns.", "salary": "₹3-7 LPA"},
    "Technical Writer": {"desc": "Create technical documentation and manuals.", "salary": "₹4-8 LPA"},
    "Project Manager": {"desc": "Lead teams and manage projects.", "salary": "₹10-18 LPA"},
    "Team Lead": {"desc": "Oversee team operations and performance.", "salary": "₹8-15 LPA"},
    "Field Engineer": {"desc": "Work onsite for installation and maintenance.", "salary": "₹5-10 LPA"},
    "Cloud Engineer": {"desc": "Design and manage cloud infrastructure.", "salary": "₹8-14 LPA"},
    "Network Engineer": {"desc": "Maintain and optimize network systems.", "salary": "₹5-10 LPA"},
    "Cybersecurity Analyst": {"desc": "Protect systems from cyber threats.", "salary": "₹6-12 LPA"},
    "Front-End Developer": {"desc": "Build client-side web applications.", "salary": "₹5-10 LPA"},
    "Back-End Developer": {"desc": "Develop server-side logic and databases.", "salary": "₹5-10 LPA"},
    "Fullstack Developer": {"desc": "Handle both front-end and back-end development.", "salary": "₹6-12 LPA"},
    "Explore general careers or internships": {"desc": "Consider internships and explore multiple fields.", "salary": "-"}
}

# ---------------- RECOMMENDATION LOGIC ----------------
def recommend_career(skills, personality, environment, work_hours):
    recommendations = []

    # Programming & Data Skills
    if any(s in skills for s in ["Programming", "Data Analysis", "Machine Learning", "AI/ML Engineering"]):
        if personality == "Analytical":
            recommendations.extend([
                ("Data Scientist", 95),
                ("AI/ML Engineer", 90),
                ("Software Developer", 85)
            ])
        elif personality == "Creative":
            recommendations.append(("Game Developer", 75))
        recommendations.extend([
            ("Front-End Developer", 80),
            ("Back-End Developer", 80),
            ("Fullstack Developer", 85)
        ])

    # Design Skills
    if any(s in skills for s in ["UI/UX Design", "Graphic Design"]):
        recommendations.extend([
            ("UI/UX Designer", 90),
            ("Graphic Designer", 80)
        ])

    # Marketing & Writing
    if any(s in skills for s in ["Marketing", "Digital Marketing", "Content Writing", "Technical Writing"]):
        if personality == "Communicative":
            recommendations.extend([
                ("Content Strategist", 90),
                ("Digital Marketing Specialist", 80),
                ("Technical Writer", 75)
            ])

    # Leadership & Management
    if any(s in skills for s in ["Leadership", "Project Management", "Team Management"]):
        if personality == "Leadership":
            recommendations.extend([
                ("Project Manager", 90),
                ("Team Lead", 85)
            ])

    # IT Infrastructure
    if any(s in skills for s in ["Cloud Computing", "Networking", "Cybersecurity", "DevOps", "Database Management"]):
        recommendations.extend([
            ("Cloud Engineer", 85),
            ("Network Engineer", 80),
            ("Cybersecurity Analyst", 85)
        ])

    # Field Work
    if environment == "Field Work":
        recommendations.append(("Field Engineer", 85))
    if environment == "Remote":
        recommendations = [r for r in recommendations if r[0] != "Field Engineer"]

    # Fallback
    if not recommendations:
        recommendations.append(("Explore general careers or internships", 50))

    # Remove duplicates
    recommendations = list({c[0]: c for c in recommendations}.values())

    return recommendations

# ---------------- COLOR MAPPING ----------------
def get_color(score):
    if score >= 85:
        return "#4CAF50"  # Green
    elif score >= 70:
        return "#FFC107"  # Amber
    else:
        return "#F44336"  # Red

# ---------------- MAIN PAGE ----------------
st.title("💼 AI Career Recommendation Tool")
st.markdown(
    "Select your skills and preferences from the **sidebar** to get personalized career recommendations."
)

if get_recommendation:
    if not skills:
        st.warning("⚠️ Please select or enter at least one skill to get recommendations.")
    else:
        careers = recommend_career(skills, personality, environment, work_hours)

        st.markdown("### Recommended Careers")
        
        num_cols = 3
        num_rows = math.ceil(len(careers) / num_cols)
        career_idx = 0

        for _ in range(num_rows):
            cols = st.columns(num_cols)
            for col in cols:
                if career_idx < len(careers):
                    career_name, score = careers[career_idx]
                    color = get_color(score)
                    desc = career_info.get(career_name, {}).get("desc", "")
                    salary = career_info.get(career_name, {}).get("salary", "")

                    # Career card
                    col.markdown(f"""
                        <div style="
                            background-color:{color};
                            padding: 15px;
                            border-radius: 15px;
                            text-align: center;
                            color: white;
                            font-weight: bold;
                            font-size: 18px;
                            box-shadow: 2px 2px 10px rgba(0,0,0,0.2);
                            margin-bottom: 10px;
                        ">
                            {career_name}<br>
                            <span style='font-weight:normal; font-size:14px;'>{desc}</span><br>
                            <span style='font-weight:normal; font-size:13px;'>Avg Salary: {salary}</span>
                        </div>
                    """, unsafe_allow_html=True)

                    col.progress(score / 100)
                    career_idx += 1

        # ---------------- DOWNLOAD PROFILE ----------------
        profile_df = pd.DataFrame([{
            "Skills": ", ".join(skills),
            "Personality": personality,
            "Environment": environment,
            "Work Hours": work_hours,
            "Recommended Careers": ", ".join([c[0] for c in careers])
        }])

        st.download_button(
            label="💾 Download Profile as CSV",
            data=profile_df.to_csv(index=False),
            file_name="career_profile.csv",
            mime="text/csv"
        )
