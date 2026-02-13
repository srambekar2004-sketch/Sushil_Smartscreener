# 🎯 Project SmartScreener: The Future of AI-Driven Talent Acquisition

> **Developed by:** Sushil  
> **Mission:** To bridge the gap between high-volume applications and quality hiring using Semantic AI.

---

## 💡 The Vision & The Plan
The traditional hiring process is broken—recruiters spend hours manual screening resumes, leading to "recruitment fatigue" and missed talent. My plan for **SmartScreener** was to build a system that doesn't just "find keywords," but actually **understands** the context of a candidate's experience.

### **Phase 1: The Problem Statement**
* **Manual Bottlenecks:** HR teams cannot efficiently process 100+ resumes per role.
* **Keyword Bias:** Traditional tools miss great candidates who use different terminology.
* **Information Overload:** Data is often presented in messy tables rather than actionable visuals.

### **Phase 2: The Solution Strategy**
My execution plan focused on three core pillars:
1. **Semantic Intelligence:** Using Cosine Similarity and TF-IDF to understand the "meaning" behind the text, not just the words.
2. **Visual Command Center:** Designing a full-page analytics dashboard to allow recruiters to compare the entire talent pool at a glance.
3. **Skill-Gap Transparency:** Creating an automated "Matched vs. Missing" breakdown to give instant feedback on candidate suitability.

---

## 🏗️ Architectural Blueprint
To ensure this project is "Production Ready," I organized the system into a modular architecture:

* **`src/`**: The engine room. Contains the UI logic, the NLP matcher, and the file processing scripts.
* **`data/`**: A secure storage area for raw resume samples and job description templates.
* **`models/`**: Repository for saved similarity models and skill-extraction libraries.
* **`app.py`**: The executive interface, built with a high-contrast theme for professional clarity.

---

## 🛠️ Technical Execution
* **Backend:** Python-based NLP pipeline utilizing `scikit-learn` for mathematical text comparison.
* **Data Extraction:** Robust parsing of `.pdf` and `.docx` using `pdfminer.six` and `python-docx`.
* **Frontend:** A customized Streamlit implementation featuring a responsive "Full-Page" graph and a signature red-accented theme.

---

## 📈 Future Roadmap (The Next Steps)
The plan doesn't stop here. My vision for the next version includes:
* **[ ] Integration with LLMs:** Using Generative AI to write automated "Candidate Summaries."
* **[ ] Live OCR:** Processing scanned image-based resumes.
* **[ ] API Connectivity:** Allowing this tool to plug directly into LinkedIn or Indeed.

---

## 🚀 How to Run the Plan
1. **Install Gear:** `pip install -r requirements.txt`
2. **Ignition:** `streamlit run src/app.py`
3. **Analyze:** Upload candidate files and watch the AI rank them against your goals.

---
*This project is part of my 2026 AI Innovation Portfolio.*