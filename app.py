import streamlit as st
import pandas as pd
import os
from groq import Groq
from data import get_college_data

st.set_page_config(page_title="CollegeCompare India", page_icon="🎓", layout="wide")

st.title("CollegeCompare India")
st.markdown("Enter your exam score and preferences to get **AI-powered college recommendations**.")
st.divider()

# ─── Helper Functions ───

def predict_chance(score, opening, closing, is_rank=True):
    """Predict admission chance based on score/rank."""
    if is_rank:
        if score <= opening:
            return "🟢 High", 90
        elif score <= closing:
            mid = (opening + closing) / 2
            if score <= mid:
                return "🟡 Medium", 60
            else:
                return "🟠 Low-Medium", 40
        else:
            return "🔴 Low", 10
    else:
        if score >= opening:
            return "🟢 High", 90
        elif score >= closing:
            mid = (opening + closing) / 2
            if score >= mid:
                return "🟡 Medium", 60
            else:
                return "🟠 Low-Medium", 40
        else:
            return "🔴 Low", 10

def get_ai_recommendation(colleges_df, exam, score, branch, category):
    """Get AI-generated personalized recommendation summary."""
    client = Groq(api_key=os.environ["GROQ_API_KEY"])
    
    top_colleges = colleges_df[colleges_df["Admission Chance"].str.contains("High|Medium")].head(5)
    college_list = top_colleges["College"].tolist() if not top_colleges.empty else ["No strong matches found"]

    prompt = f"""
You are an expert Indian college admissions counselor.

Student Profile:
- Exam: {exam}
- Score/Rank: {score}
- Preferred Branch: {branch}
- Category: {category}
- Top Matching Colleges: {', '.join(college_list)}

Give a friendly, personalized 4-5 line recommendation summary:
1. Assess their chances honestly
2. Name their top 2-3 colleges to target
3. Give one practical tip for their admission process
4. End with an encouraging line

Keep it concise, warm, and specific to Indian admissions context.
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300
    )
    return response.choices[0].message.content

# ─── API Key ───
st.subheader("🔑 Enter Your Groq API Key")
api_key = st.text_input("API Key", type="password", placeholder="gsk_...", help="Get free key at console.groq.com")
if api_key:
    os.environ["GROQ_API_KEY"] = api_key
st.divider()

# ─── User Inputs ───
st.subheader("📋 Your Details")

col1, col2, col3, col4 = st.columns(4)

with col1:
    exam = st.selectbox("Exam", ["JEE Main", "CUET"])

with col2:
    if exam == "JEE Main":
        score = st.number_input("Your JEE Rank", min_value=1, max_value=200000, value=5000)
    else:
        score = st.number_input("Your CUET Score (out of 200)", min_value=0, max_value=200, value=160)

with col3:
    branch = st.selectbox("Preferred Branch", ["Computer Science", "Electronics", "Mechanical", "Civil", "Any"])

with col4:
    category = st.selectbox("Category", ["General", "OBC", "SC", "ST"])

state_pref = st.selectbox("Preferred State (optional)", ["Any", "Delhi", "Tamil Nadu", "Telangana", "Karnataka", "Kerala", "Uttar Pradesh", "Rajasthan", "Madhya Pradesh", "Odisha", "Puducherry"])

st.divider()

# ─── Search Button ───
if st.button("🔍 Find My Colleges", type="primary", use_container_width=True):
    if not api_key:
        st.error("Please enter your Groq API key.")
    else:
        jee_df, cuet_df = get_college_data()
        df = jee_df if exam == "JEE Main" else cuet_df
        is_rank = exam == "JEE Main"

        # Filter by category
        df = df[df["category"] == category]

        # Filter by branch
        if branch != "Any":
            df = df[df["branch"] == branch]

        # Filter by state
        if state_pref != "Any":
            df = df[df["state"] == state_pref]

        if df.empty:
            st.warning("No colleges found for your filters. Try changing branch or state.")
        else:
            # Predict chances
            results = []
            for _, row in df.iterrows():
                if is_rank:
                    chance_label, chance_pct = predict_chance(score, row["opening_rank"], row["closing_rank"], is_rank=True)
                else:
                    chance_label, chance_pct = predict_chance(score, row["opening_score"], row["closing_score"], is_rank=False)
                results.append({
                    "College": row["college"],
                    "Branch": row["branch"],
                    "Type": row["type"],
                    "State": row["state"],
                    "chance_label": chance_label,
                    "Admission Chance": chance_label,
                    "Chance %": chance_pct
                })

            results_df = pd.DataFrame(results).sort_values("Chance %", ascending=False)

            # ── Results Table ──
            st.subheader("Matching Colleges")
            st.dataframe(
                results_df[["College", "Branch", "Type", "State", "Admission Chance"]],
                use_container_width=True,
                hide_index=True
            )

            # ── Summary Stats ──
            col_h, col_m, col_l = st.columns(3)
            with col_h:
                st.metric("🟢 High Chance", len(results_df[results_df["Chance %"] == 90]))
            with col_m:
                st.metric("🟡 Medium Chance", len(results_df[results_df["Chance %"] == 60]))
            with col_l:
                st.metric("🔴 Low Chance", len(results_df[results_df["Chance %"] <= 40]))

            st.divider()

            # ── AI Recommendation ──
            with st.spinner("Generating your personalized recommendation..."):
                try:
                    ai_summary = get_ai_recommendation(results_df, exam, score, branch, category)
                    st.subheader("AI Counselor Recommendation")
                    st.info(ai_summary)
                except Exception as e:
                    st.error(f"AI recommendation failed: {str(e)}")

        st.success("Search complete!")