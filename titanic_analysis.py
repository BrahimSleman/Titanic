import pandas as pd

# ============================
# DATA CLEANING
# ============================

df = pd.read_csv(r"C:\Users\ASUS\Desktop\Pandas\Titanic\train.csv")

# Drop Cabin column (77% missing, unreliable to estimate)
df = df.drop(columns=['Cabin'])

# Fill missing Embarked with the most common port
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# Extract title from Name (Mr, Mrs, Miss, etc.)
df['Title'] = df['Name'].str.split(',').str[1].str.split('.').str[0].str.strip()

# Fill missing Age using median age per title (more accurate than a single global median)
df['Age'] = df.groupby('Title')['Age'].transform(lambda x: x.fillna(x.median()))

# Check for duplicate rows
print("Duplicate rows:", df.duplicated().sum())

# Sanity check Age and Fare ranges
print(df['Age'].describe())
print(df['Fare'].describe())

# Investigate zero-fare passengers (likely employees/special cases, not an error)
print("Zero-fare passengers:", (df['Fare'] == 0).sum())
print(df[df['Fare'] == 0])

# Investigate highest fares (family/group tickets, not an error)
print(df.sort_values('Fare', ascending=False).head(10))

# Check if ticket prefix (letters) correlates with fare/class
df['Has_Prefix'] = df['Ticket'].str.contains(r'[A-Za-z]')
print(df.groupby('Has_Prefix')[['Fare', 'Pclass']].mean())

# Save cleaned dataset
df.to_csv(r"C:\Users\ASUS\Desktop\Pandas\Titanic\titanic_cleaned.csv")


# ============================
# EXPLORATORY DATA ANALYSIS
# ============================

# Overall survival rate, and by sex
print("Overall survival rate:", df['Survived'].mean())
print(df.groupby('Sex')['Survived'].mean())
print(df['Sex'].value_counts())

# Survival by passenger class
print(df.groupby('Pclass')['Survived'].mean())

# Survival by sex AND class combined
print(df.groupby(['Sex', 'Pclass'])['Survived'].mean())

# Children vs non-children survival
df['Is_Child'] = df['Age'] < 12
print(df.groupby('Is_Child')['Survived'].mean())

child_survivors = df[(df['Is_Child'] == True) & (df['Survived'] == 1)].shape[0]
total_survivors = df[df['Survived'] == 1].shape[0]
print("Share of survivors who were children:", child_survivors / total_survivors)
print(df['Is_Child'].value_counts())
print("Overall share of children on board:", df['Is_Child'].mean())

# Fare by class, excluding zero-fare rows (checking if outliers skew the average)
print(df[df['Fare'] > 0].groupby('Pclass')['Fare'].mean())
print(df.groupby('Pclass')['Fare'].mean())

# Survival by embarkation port, and whether it's linked to class/sex instead
print(df.groupby('Embarked')['Survived'].mean())
print(df.groupby('Embarked')['Pclass'].mean())
print(df.groupby('Embarked')['Sex'].value_counts())
print(df.groupby(['Sex', 'Pclass', 'Embarked'])['Survived'].mean().sort_values(ascending=False))

# Family size and survival
df['Family_Size'] = df['SibSp'] + df['Parch']
print(df.groupby('Family_Size')['Survived'].mean())
print(df.groupby('Family_Size')['Survived'].value_counts())
print(df['Family_Size'].value_counts().sort_values(ascending=False))