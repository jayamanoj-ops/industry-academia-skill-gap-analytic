import pandas as pd

def preprocess_jobs():
    df = pd.read_csv("../data/job_postings.csv")
    df['skills'] = df['skills'].str.lower()
    df.to_csv("../data/job_postings_clean.csv", index=False)
    print("Preprocessed job postings saved.")

if __name__ == "__main__":
    preprocess_jobs()
