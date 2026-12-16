# Job Recommendation System Using TF-IDF

A content-based Job Recommendation System developed using Python and Natural Language Processing (NLP) techniques. The project uses **TF-IDF (Term Frequency–Inverse Document Frequency)** vectorization and **Cosine Similarity** to recommend relevant job opportunities based on the user's skills, interests, and uploaded resume.

The system processes job descriptions by cleaning and preprocessing textual data, extracting relevant features, and converting job-related information into numerical vectors using TF-IDF. It then calculates cosine similarity between the user's profile or resume and available job listings to identify and rank the most relevant opportunities.

### Key Features
- **Text Preprocessing:** Cleans and prepares job-related textual data.
- **TF-IDF Vectorization:** Converts job descriptions and user information into numerical feature vectors.
- **Cosine Similarity:** Measures the similarity between user profiles and job descriptions.
- **Resume-Based Recommendations:** Extracts relevant information from uploaded resumes to improve job matching.
- **Job Ranking:** Ranks job opportunities based on their relevance to the user's profile.
- **Content-Based Filtering:** Recommends jobs based on textual similarity rather than user ratings or collaborative interactions.

### Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- Natural Language Processing (NLP)
- TF-IDF Vectorizer
- Cosine Similarity
- PyPDF (for PDF resume extraction)

### Objective
The objective of this project is to simplify job searching by automatically identifying relevant opportunities from a dataset of job listings, reducing the effort required to manually search and compare multiple job descriptions.
