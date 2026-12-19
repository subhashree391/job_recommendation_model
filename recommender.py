from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def get_recommendations(user_input, vectorizer, vectors, df, top_n=10):
    user_vector = vectorizer.transform([user_input])
    scores = cosine_similarity(user_vector, vectors)
                               
    top_jobs = []
    seen_titles = set()

    for idx in np.argsort(scores[0])[::-1]:
       title = df.iloc[idx]["Job Title"]

       if title not in seen_titles:
           seen_titles.add(title)
           top_jobs.append(idx)

       if len(top_jobs) == top_n:
            break

    recommendations = df.iloc[top_jobs][["Job Title", "Company", "location", "skills"]].reset_index(drop=True)
   
    
    return recommendations