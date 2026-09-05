# FUTURE_ML_03: Resume & Candidate Screening System

A Machine Learning and Natural Language Processing (NLP) decision-support system built to automate resume screening, score candidates based on job description fit, and perform automated skill gap analysis[cite: 1].

Developed as part of the **Future Interns Machine Learning Track (Task 3)**[cite: 1].

---

## 📌 Problem Statement
Hiring teams manually review hundreds of resumes for a single job opening—a process that is slow, inconsistent, and prone to human bias[cite: 1]. 

This project addresses those inefficiencies by building an intelligent NLP pipeline that:
1. Standardizes and preprocesses unstructured resume text[cite: 1].
2. Extracts domain-specific technical and soft skills[cite: 1].
3. Computes objective role-fit similarity scores comparing resumes against job descriptions[cite: 1].
4. Identifies exact skill gaps to assist recruiters in making faster, data-driven candidate shortlisting decisions[cite: 1].

---

## ✨ Key Features
*   **Text Preprocessing Pipeline:** Cleans unstructured text, strips URLs/emails/special characters, and filters standard English stopwords using NLTK[cite: 1].
*   **NLP Skill Extraction:** Uses spaCy entity and pattern matching against a domain taxonomy to extract technical and domain skills (e.g., Python, SQL, Docker, Scikit-Learn, AWS)[cite: 1].
*   **Hybrid Role-Fit Scoring:** Combines TF-IDF textual vectorization and Cosine Similarity (60% weight) with direct skill keyword overlap (40% weight) to calculate an overall fit percentage score[cite: 1].
*   **Automated Skill Gap Analysis:** Highlights exact missing skills required by the job description that were absent from candidate resumes[cite: 1].
*   **Automated Reporting:** Generates a candidate leaderboard and exports operational CSV reports for recruitment teams[cite: 1].

---

## 📁 Repository Structure
```text
FUTURE_ML_03/
├── data/                       # Dataset directory (resumes / job descriptions)
├── src/                        # Source code package
│   ├── __init__.py             # Package marker
│   ├── preprocessing.py        # Text cleaning and stopword removal module
│   ├── skills.py               # spaCy and regex skill extraction module
│   └── matcher.py              # TF-IDF, Cosine Similarity, and scoring logic
├── outputs/                    # Output reports (CSVs)
│   └── candidate_screening_report.csv
├── .gitignore                  # Git tracking exclusion rules
├── main.py                     # Master execution pipeline
├── README.md                   # Project documentation
└── requirements.txt            # Python dependencies
```[cite: 1]

---

## 🛠️ Tech Stack & Dependencies
*   **Language:** Python 3.10+[cite: 1].
*   **NLP & Text Processing:** spaCy (en_core_web_sm), NLTK[cite: 1].
*   **Machine Learning & Vectorization:** scikit-learn (TF-IDF Vectorizer, Cosine Similarity)[cite: 1].
*   **Data Manipulation:** pandas, numpy[cite: 1].

---

## 🚀 Getting Started

**1. Clone the Repository**
```bash
git clone [https://github.com/your-username/FUTURE_ML_03.git](https://github.com/iannzee/FUTURE_ML_03.git)
cd FUTURE_ML_03
```[cite: 1]

**2. Set Up Virtual Environment**
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```[cite: 1]

**3. Install Dependencies & Download Language Models**
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```[cite: 1]

**4. Run the Pipeline**
```bash
python main.py
```[cite: 1]

---

## 💼 Business Impact & Use Case
*   **Recruiter Efficiency:** Reduces initial resume triage time by automatically ranking top applicants[cite: 1].
*   **Unbiased Shortlisting:** Evaluation is based on mathematical text similarity and skill matrix matching rather than subjective formatting choices[cite: 1].
*   **Actionable Insights:** Recruiter teams can instantly see why a candidate ranked lower by referencing the Missing Required Skills output field[cite: 1].
