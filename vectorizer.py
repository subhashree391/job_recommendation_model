import sklearn as skl
from sklearn.feature_extraction.text import TfidfVectorizer

def build_vectorizer(text):

    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform(text)
    
    return vectorizer, vectors
