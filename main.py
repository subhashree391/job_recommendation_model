from data_loader import load_data
from cleaning import clean_data
from feature_engineering import engineer_features
from vectorizer import build_vectorizer
from recommender import get_recommendations
from resume_reader import extract_resume_text, clean_resume_text

path = "job_dataset/job_descriptions.csv"

if __name__ == "__main__":
    df = load_data(path)
  
    df = clean_data(df)
    df = engineer_features(df)
    vectorizer, vectors = build_vectorizer(df['combined_text'])
    pdf_input = input("Enter the path to your resume (PDF): ")
    extracted_text = extract_resume_text(pdf_input)
    clean_text = clean_resume_text(extracted_text)
    recommendations = get_recommendations(clean_text, vectorizer, vectors, df, top_n=10)
    print(recommendations)