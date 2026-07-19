# Titanic Dataset: Data Cleaning & Exploratory Analysis

## Description
This project cleans and processes the Titanic passenger dataset, handling missing values and inconsistencies, then explores the relationship between multiple factors (sex, class, age, family size) and survival likelihood — applying data analysis skills using Python's Pandas library.

## Dataset
The dataset was sourced from [Kaggle's Titanic competition](https://www.kaggle.com/c/titanic/data) and contains 891 rows, each representing an individual passenger. It includes information such as passenger class (Pclass), sex, age, number of siblings/spouses aboard (SibSp), number of parents/children aboard (Parch), ticket number, fare paid, port of embarkation, and survival status.

## What Was Done

Data Cleaning:
- Handled missing values in Age (using median per passenger title) and Embarked (using the most frequent value)
- Removed the Cabin column due to excessive missing data (~77%)
- Checked for and confirmed no duplicate rows
- Validated data realism, including Fare and Age distributions, investigating outliers such as zero-fare tickets and high-fare group bookings

Exploratory Data Analysis:
- Analyzed survival rates by sex, passenger class, and their combination
- Explored the relationship between age (specifically children) and survival
- Investigated family size (siblings/spouses + parents/children) and its effect on survival likelihood
- Examined ticket structure and its correlation with fare and class

## Key Findings
- Male passengers significantly outnumbered female passengers (577 vs. 314)
- Survival rates were substantially higher for women and children compared to men
- First-class passengers had notably higher survival rates than second or third class
- Passengers with a small to moderate family size (1-3 relatives aboard) had the highest survival rates, while traveling alone or with a large family lowered survival chances
- Port of embarkation had a minor influence on survival, though this effect appears partly linked to differences in passenger class distribution across ports

## Tools & Libraries
- Python (core language)
- Pandas — primary library used for data manipulation and analysis

Key Methods & Functions Used:

*Data Cleaning:*
drop(), fillna(), mode(), groupby(), transform(), duplicated(), sort_values(), str.contains(), str.split(), str.strip()

*Exploratory Data Analysis:*
groupby(), mean(), value_counts(), sort_values()

*Data Inspection:*
head(), info(), describe(), shape, isnull()