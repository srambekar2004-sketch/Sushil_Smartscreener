import streamlit as st
import os
import sys
import pandas as pd

# --- PATH INSURANCE ---
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

from resume_parser import extract_text
from preprocess import clean_text
from matcher import calculate_similarity

# --- SKILL EXTRACTION LOGIC ---
def extract_skills(text):
    skill_library = [
        "python", "java", "javascript", "sql", "aws", "docker", "kubernetes",
        "machine learning", "data science", "react", "angular", "c++", 
        "project management", "agile", "nlp", "tensorflow", "pytorch", "flask"
    ]
    found_skills = set()
    for skill in skill_library:
        if skill in text.lower():
            found_skills.add(skill.title())
    return found_skills

# --- PAGE CONFIG ---
st.set_page_config(page_title="Sushil's SmartScreener", page_icon="🎯", layout="wide")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@700&family=Playfair+Display:wght@900&display=swap');
    
    /* 1. FORCE WHITE THEME */
    .stApp { background-color: #FFFFFF !important; color: #000000 !important; }
    label, p, span, div, .stMarkdown { color: #000000 !important; }

    /* 2. HEADER STYLE */
    .header-container { display: flex; align-items: center; padding: 20px 0px; }
    .logo-circle {
        width: 55px; height: 55px; background-color: #D32F2F; border-radius: 50%;
        display: flex; align-items: center; justify-content: center;
        color: white !important; font-family: 'Montserrat'; font-size: 28px; font-weight: bold; margin-right: 20px;
    }
    .main-title { font-family: 'Playfair Display', serif; font-size: 42px; color: #D32F2F !important; margin: 0; }

    /* 3. JD BOX & BLINKING CURSOR */
    .stTextArea textarea {
        background-color: #FFFFFF !important;
        color: #000000 !important;
        border: 2px solid #D32F2F !important;
        caret-color: #D32F2F !important;
    }

    /* 4. UPLOAD BOX FIX */
    [data-testid="stFileUploader"] {
        background-color: #FFFFFF !important;
        border: 2px solid #D32F2F !important;
        color: #000000 !important;
    }
    [data-testid="stFileUploader"] label, [data-testid="stFileUploader"] p, [data-testid="stFileUploader"] span, [data-testid="stFileUploader"] small {
        color: #000000 !important;
    }
    button[kind="secondary"] {
        background-color: #D32F2F !important;
        color: white !important;
        border: none !important;
    }

    /* 5. BUTTON STYLING (Analyze & Download) */
    .stButton>button, .stDownloadButton>button {
        background: #D32F2F !important;
        color: white !important;
        font-weight: bold;
        border-radius: 8px;
        height: 50px;
        width: 100%;
        border: none;
    }
    .stButton>button:hover, .stDownloadButton>button:hover {
        background: #B71C1C !important;
    }

    /* 6. SPACING */
    .chart-spacer {
        margin-top: 60px;
        margin-bottom: 20px;
        width: 100%;
    }

    /* Skill Tags */
    .skill-tag { display: inline-block; padding: 5px 15px; border-radius: 20px; margin: 5px; font-size: 13px; font-weight: bold; }
    .matched { background-color: #E8F5E9; color: #2E7D32; border: 1px solid #2E7D32; }
    .missing { background-color: #FFEBEE; color: #C62828; border: 1px solid #C62828; }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.markdown(f"""
    <div class="header-container">
        <div class="logo-circle">S</div>
        <div class="main-title">Sushil's SmartScreener</div>
    </div>
    <div style="margin-left: 75px; color: #555 !important; font-size: 14px; margin-top: -10px; font-family: Montserrat;">
        Professional AI Screening Engine
    </div>
""", unsafe_allow_html=True)

st.write("") 

# --- INPUT SECTION ---
col1, col2 = st.columns(2, gap="large")
with col1:
    st.markdown("<h4 style='color: #D32F2F;'>📝 Job Description</h4>", unsafe_allow_html=True)
    jd_input = st.text_area("JD", height=250, label_visibility="collapsed", placeholder="Paste requirements here...")
with col2:
    st.markdown("<h4 style='color: #D32F2F;'>📂 Upload Resumes</h4>", unsafe_allow_html=True)
    uploaded_files = st.file_uploader("Upload", type=["pdf", "docx"], accept_multiple_files=True, label_visibility="collapsed")

# --- EXECUTION ---
if st.button("🚀 ANALYZE & RANK"):
    if jd_input and uploaded_files:
        results = []
        jd_skills = extract_skills(jd_input)
        
        with st.spinner('Processing & Generating Report...'):
            for file in uploaded_files:
                temp_path = file.name
                with open(temp_path, "wb") as f: f.write(file.getbuffer())
                
                raw_text = extract_text(temp_path)
                resume_skills = extract_skills(raw_text)
                score = calculate_similarity(clean_text(raw_text), clean_text(jd_input))
                
                results.append({
                    "Candidate": file.name,
                    "Score": score,
                    "Matched": jd_skills.intersection(resume_skills),
                    "Missing": jd_skills.difference(resume_skills)
                })
                os.remove(temp_path)

        # --- PREPARE DATA ---
        df_results = pd.DataFrame(results).sort_values(by="Score", ascending=False)
        
        # --- DOWNLOAD SECTION (NEW) ---
        # Convert sets to string for clean CSV output
        csv_df = df_results.copy()
        csv_df['Matched'] = csv_df['Matched'].apply(lambda x: ', '.join(list(x)))
        csv_df['Missing'] = csv_df['Missing'].apply(lambda x: ', '.join(list(x)))
        csv = csv_df.to_csv(index=False).encode('utf-8')

        st.markdown("<div class='chart-spacer'></div>", unsafe_allow_html=True)
        
        c1, c2 = st.columns([3, 1]) # Column layout to put download button on the right
        with c1:
             st.markdown("<h2 style='text-align: left; color: #D32F2F;'>📊 Match Score Overview</h2>", unsafe_allow_html=True)
        with c2:
             # The Download Button
             st.download_button(
                 label="📥 Download Report",
                 data=csv,
                 file_name="Sushil_SmartScreener_Report.csv",
                 mime="text/csv"
             )

        # --- FULL PAGE GRAPH ---
        st.bar_chart(df_results.set_index("Candidate")["Score"], color="#D32F2F", use_container_width=True, height=500)

        # --- DETAILED ANALYSIS ---
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<h3 style='color: #D32F2F;'>🏆 Detailed Candidate Analysis</h3>", unsafe_allow_html=True)
        for index, res in df_results.iterrows():
            with st.expander(f"👤 {res['Candidate']} — {res['Score']}% Match"):
                c1, c2 = st.columns(2)
                with c1:
                    st.write("**Matched Skills:**")
                    if res['Matched']:
                        for s in res['Matched']: st.markdown(f'<span class="skill-tag matched">{s}</span>', unsafe_allow_html=True)
                    else: st.write("None")
                with c2:
                    st.write("**Missing Skills:**")
                    if res['Missing']:
                        for s in res['Missing']: st.markdown(f'<span class="skill-tag missing">{s}</span>', unsafe_allow_html=True)
                    else: st.write("No skill gaps!")
        
        st.success("Analysis Complete! You can now download the report above.")
    else:
        st.error("Please provide both JD and Resumes.")

# --- FOOTER ---
st.markdown("<br><br><br><hr style='border: 1px solid #D32F2F; opacity: 0.3;'>", unsafe_allow_html=True)
st.markdown("<div style='text-align: center; color: #000; font-family: Montserrat;'>Developed by <b>Sushil</b> | AI Resume Screening Project 2026</div>", unsafe_allow_html=True)