import pandas as pd

def analyze_skills():
    jobs = pd.read_csv("../data/job_postings_clean.csv")
    academic = pd.read_csv("../data/academic_courses.csv")

    job_skills = set(",".join(jobs['skills']).split(","))
    academic_skills = set(",".join(academic['skills']).split(","))

    gap = job_skills - academic_skills

    print("Identified Skill Gaps:", gap)
    pd.DataFrame(list(gap), columns=["Missing Skills"]).to_csv("../data/skill_gaps.csv", index=False)

if __name__ == "__main__":
    analyze_skills()
