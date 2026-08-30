import pandas as pd
from src.preprocessing import clean_text
from src.matcher import evaluate_candidates

def load_sample_job_description() -> str:
    return """
    We are looking for a Senior Machine Learning Engineer with strong experience in Python,
    SQL, scikit-learn, pandas, and NLP. The candidate should be proficient in feature engineering,
    spacy, model deployment with FastAPI, Docker, and Git. Strong communication and problem solving
    skills are required. Knowledge of AWS or Azure is a plus.
    """

def load_sample_resumes() -> pd.DataFrame:
    data = {
        'candidate_name': [
            'Alice Smith (ML Specialist)',
            'Bob Jones (Web Developer)',
            'Charlie Brown (Data Analyst)',
            'Diana Prince (Junior ML Developer)'
        ],
        'resume_text': [
            "Experienced Machine Learning Engineer proficient in Python, SQL, pandas, scikit-learn, and NLP. Built NLP models using spacy and NLTK. Skilled in Docker, Git, FastAPI, and AWS. Great problem solving and teamwork.",
            "Full Stack Web Developer with expert skills in JavaScript, React, Node.js, HTML, CSS, and MongoDB. Basic knowledge of Python and Git. Strong communication skills.",
            "Data Analyst with expertise in SQL, Excel, Power BI, Tableau, Python, and pandas. Strong background in statistics and data analysis. Experience with feature engineering and communication.",
            "Junior ML Developer passionate about machine learning, Python, scikit-learn, and statistics. Familiar with Git, Linux, and C++. Eager to learn Docker and cloud platforms."
        ]
    }
    return pd.DataFrame(data)

if __name__ == '__main__':
    print("==================================================")
    print(" RESUME & CANDIDATE SCREENING SYSTEM ")
    print("==================================================\n")
    
    # 1. Load Data
    job_desc = load_sample_job_description()
    resumes_df = load_sample_resumes()
    
    # 2. Preprocess Text Data
    print("1. Preprocessing candidate resumes & job description...")
    resumes_df['cleaned_resume'] = resumes_df['resume_text'].apply(clean_text)
    
    # 3. Score and Rank Candidates
    print("2. Scoring, ranking, and performing skill gap analysis...")
    ranked_df = evaluate_candidates(resumes_df, job_desc)
    
    # 4. Display Results
    print("\n================ CANDIDATE RANKING LEADERBOARD ================")
    display_cols = ['Rank', 'Candidate Name', 'Fit Score (%)', 'Matched Skills', 'Missing Required Skills']
    print(ranked_df[display_cols].to_string(index=False))
    
    # 5. Export Output
    output_path = 'outputs/candidate_screening_report.csv'
    ranked_df.to_csv(output_path, index=False)
    print(f"\nScreening report saved successfully to '{output_path}'.")