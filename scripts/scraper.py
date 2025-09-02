import requests
from bs4 import BeautifulSoup
import pandas as pd

# Simulated scraping function
def scrape_jobs():
    sample_jobs = [
        {"title": "Data Scientist", "skills": "Python, Machine Learning, SQL, NLP"},
        {"title": "Software Engineer", "skills": "C++, Python, Git, Linux"},
        {"title": "AI Engineer", "skills": "Deep Learning, TensorFlow, PyTorch, Python"},
    ]
    df = pd.DataFrame(sample_jobs)
    df.to_csv("../data/job_postings.csv", index=False)
    print("Sample job postings saved to data/job_postings.csv")

if __name__ == "__main__":
    scrape_jobs()
