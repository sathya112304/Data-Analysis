import pandas as pd

def calculate_demographic_data():
    column_names = [
        "age", "workclass", "fnlwgt", "education", "education-num",
        "marital-status", "occupation", "relationship", "race", "sex",
        "capital-gain", "capital-loss", "hours-per-week", "native-country", "salary"
    ]

    df = pd.read_csv("demographic_data.csv", header=None, names=column_names)

    # Clean all string columns
    df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

    race_count = df['race'].value_counts()

    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)

    advanced_edu = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_edu_rich = round((df[advanced_edu]['salary'] == '>50K').mean() * 100, 1)
    lower_edu_rich = round((df[~advanced_edu]['salary'] == '>50K').mean() * 100, 1)

    min_work_hours = df['hours-per-week'].min()

    rich_min_workers = df[(df['hours-per-week'] == min_work_hours) & (df['salary'] == '>50K')]
    rich_percentage = round((len(rich_min_workers) / len(df[df['hours-per-week'] == min_work_hours])) * 100, 1)

    # Safe handling of empty country_rich
    rich_df = df[df['salary'] == '>50K']
    if not rich_df.empty:
        country_rich = rich_df['native-country'].value_counts(normalize=True) * 100
        highest_earning_country = country_rich.idxmax()
        highest_earning_country_percentage = round(country_rich.max(), 1)
    else:
        highest_earning_country = None
        highest_earning_country_percentage = 0.0

    top_IN_occupation = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]['occupation'].mode()
    top_IN_occupation = top_IN_occupation[0] if not top_IN_occupation.empty else None

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_edu_rich,
        'lower_education_rich': lower_edu_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }