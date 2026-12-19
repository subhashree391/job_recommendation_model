# Resume-to-Job Recommendation System

A content-based job recommender that reads a candidate's **PDF resume** and returns the most relevant job postings from a dataset of over 1 million listings (developed and tested on a 20,000-row random sample, see Limitations), using **TF-IDF vectorization** and **cosine similarity**, with a diversification step so the top results are not ten copies of the same posting.

## How it works

```
Resume (PDF)                          Job dataset (CSV)
     |                                       |
extract text (pypdf)                  load -> clean -> engineer features
     |                                       |
clean text                            build combined_text per job
     |                                       |
     |                              fit TF-IDF vectorizer (jobs corpus)
     |                                       |
transform with the SAME fitted vectorizer    |
     \_______________  cosine similarity  ___/
                          |
                rank + diversify results
                          |
                   Top-N recommendations
```

1. **Load and clean** the job dataset: drop duplicates, drop irrelevant columns (coordinates, contact details, company profile), parse dates.
2. **Engineer features**: split the `Experience` range into numeric min/max, parse `Salary Range` into an average salary, and build one `combined_text` field from Job Description, skills, Responsibilities and Benefits.
3. **Vectorize** the `combined_text` corpus with `TfidfVectorizer` (English stop words removed).
4. **Parse the resume**: extract text from the PDF with `pypdf`, then normalize whitespace.
5. **Match**: transform the resume with the already-fitted vectorizer (so both live in the same vector space) and score every job with cosine similarity.
6. **Diversify**: cap how many results can come from the same job template, so the final list shows variety rather than near-identical postings.

## Project structure

```
job_recommendation_model/
├── data_loader.py          # load_data(path) -> DataFrame
├── cleaning.py             # clean_data(df) -> DataFrame
├── feature_engineering.py  # engineer_features(df) -> DataFrame (+ combined_text)
├── vectorizer.py           # build_vectorizer(text) -> (vectorizer, vectors)
├── resume_reader.py        # extract_resume_text(pdf_path), clean_resume_text(text)
├── recommender.py          # get_recommendations(...) -> DataFrame
├── main.py                 # orchestrates the pipeline
└── job_dataset/
    └── job_descriptions.csv
```

Each file has one responsibility, and `main.py` only wires them together.

## Setup

```bash
git clone <url>
cd job_recommendation_model

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

pip install pandas numpy scikit-learn pypdf
```

### Dataset

This project uses the Kaggle **Job Description Dataset** (a synthetic dataset of job postings): https://www.kaggle.com/datasets/ravindrasinghrana/job-description-dataset

Download it and place the CSV at:

```
job_dataset/job_descriptions.csv
```

The CSV is not included in this repository because of its size.

## Usage

```bash
python main.py
```

When prompted, enter the path to your resume:

```
Enter the path to your resume (PDF): C:\path\to\resume.pdf
```

### Example output

```
                  Job Title            Company   location                                  skills
0      Supply Chain Manager           Allstate      Vaduz   Supply chain management Inventory control ...
1      Supply Chain Analyst     Kimberly-Clark     Tehran   Supply chain analysis Data analytics ...
2          Purchasing Agent              Dover  N'Djamena   Supply chain logistics Inventory management ...
3        Operations Manager    Thor Industries     Bamako   Supply chain logistics and management ...
4         Inventory Analyst   Marsh & McLennan     Manama   Inventory management Stock control ...
```

## Design decisions

- **Fit once, transform everywhere.** The TF-IDF vectorizer is fitted on the job corpus only. The resume is transformed with that same fitted object, because cosine similarity is only meaningful when both vectors share one vocabulary and weighting scheme.
- **Merged text field.** Job Description, skills, Responsibilities and Benefits are concatenated into a single field and vectorized together. The skills column partly overlaps the description, so merging loses little, and it keeps the system to one vectorizer.
- **Diversification after ranking.** The dataset contains very few unique description/skills templates relative to its size (376 unique values across more than 1M rows), so a plain top-N returned the same posting repeated across different companies. Capping results per template fixes the repetition.
- **No train/test split.** The system is unsupervised similarity matching with no labels to predict, so a conventional split does not apply. Evaluation is done by manually inspecting recommendations for different resumes.

## Limitations

- **Synthetic data.** The dataset's descriptions are templated, so results reflect template similarity more than real-world posting variety.
- **Relevance vs. variety trade-off.** Diversification draws from a wider candidate pool, so lower-ranked slots can include weaker matches (for example, a marketing role appearing for a supply-chain resume).
- **Keyword-based matching.** TF-IDF matches on shared vocabulary, so synonyms ("ML" vs "machine learning") are not recognized as equivalent.
- **Structured fields are not used in scoring yet.** Experience range, salary, location and work type are cleaned but do not currently filter or weight results.
- **Resume parsing.** `pypdf` can scramble reading order on multi-column or heavily designed resumes.
- **Not tested at full scale.** All development and testing used a random 20,000-row sample (`df.sample(20000)` in `main.py`), because fitting TF-IDF and scoring against 1M+ rows was too slow on a local machine. The full dataset has not been run end to end. Since the dataset has very few unique posting texts, deduplicating before vectorizing is the planned way to make a full run practical.

## Roadmap

- Minimum-similarity threshold applied before diversification
- Filter or weight results by the candidate's experience level, location and preferences
- Sentence-embedding matching (e.g. sentence-transformers) to capture synonyms and semantics
- Skill extraction from the resume for separate skills-vs-skills scoring
- Persist the fitted vectorizer and matrix (`joblib`) to avoid refitting on every run
- Command-line argument for the dataset path, and an API/web interface for resume upload
- Show similarity scores alongside each recommendation

## Tech stack

Python, pandas, NumPy, scikit-learn (TF-IDF, cosine similarity), pypdf
