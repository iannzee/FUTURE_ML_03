import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.skills import extract_skills

def evaluate_candidates(candidates_df: pd.DataFrame, job_description: str) -> pd.DataFrame:
    """
    Ranks candidates based on textual similarity, skill overlap, and identifies missing skills.
    """
    job_skills = extract_skills(job_description)
    
    # 1. TF-IDF Textual Similarity
    corpus = [job_description] + candidates_df['cleaned_resume'].tolist()
    vectorizer = TfidfVectorizer(max_features=3000, ngram_range=(1, 2))
    tfidf_matrix = vectorizer.fit_transform(corpus)
    
    # Cosine similarity between job description (index 0) and all candidate resumes
    similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
    
    results = []
    
    for idx, row in candidates_df.iterrows():
        cand_name = row['candidate_name']
        resume_text = row['resume_text']
        cand_skills = extract_skills(resume_text)
        
        # Calculate Skill Overlap
        matched_skills = cand_skills.intersection(job_skills)
        missing_skills = job_skills - cand_skills
        
        skill_match_rate = (len(matched_skills) / len(job_skills)) if job_skills else 0.0
        text_sim_score = similarity_scores[idx]
        
        # Combined Overall Fit Score (60% Text Similarity + 40% Skill Match Rate)
        final_score = round((0.6 * text_sim_score + 0.4 * skill_match_rate) * 100, 2)
        
        results.append({
            'Candidate Name': cand_name,
            'Fit Score (%)': final_score,
            'Text Similarity Score': round(text_sim_score, 3),
            'Matched Skills': ", ".join(sorted(matched_skills)) if matched_skills else "None",
            'Missing Required Skills': ", ".join(sorted(missing_skills)) if missing_skills else "None",
            'Total Skills Identified': len(cand_skills)
        })
        
    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values(by='Fit Score (%)', ascending=False).reset_index(drop=True)
    results_df['Rank'] = results_df.index + 1
    
    return results_df