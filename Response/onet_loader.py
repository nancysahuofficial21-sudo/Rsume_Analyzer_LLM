import pandas as pd

def load_skills():
    df = pd.read_csv(
        "data/Software Skills.txt",
        sep="\t"
    )
    return df

def get_skill_list():
    df = load_skills()
    skills = df["Element Name"].dropna().unique().tolist()
    return skills