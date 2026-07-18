import pandas as pd
df = pd.read_csv('customer_shopping_behavior.csv')
# print(df.head())

# print(df.info())


# print(df.describe())

# print(df.describe(include = 'all'))


# print(df.isnull().sum())

df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.mean()))

# print(df.isnull().sum()


df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
# print(df.columns)




## create a column  for age_group:
# df['Age Group'] = pd.cut(df['Age'], bins=[0, 18, 35, 65, 100], labels=['Teen', 'Young Adult', 'Adult', 'Senior'])
df['age_group'] = pd.qcut(df['age'], q = 4, labels = ['teen', 'young adult', 'adult', 'senior'])

# print(df['age_group'].head())

# print(df['age_group'].value_counts(normalize = True))


# print(df[['age','age_group']].head(10))

# print(df[['age','age_group']].head(10).to_string(index=False))




## create column named by purchase_frequnecy
df['purchase_Frequency'] = pd.qcut(df['previous_purchases'], q=4, labels=['low', 'medium', 'high', 'very high'])

# print(df[['previous_purchases','purchase_Frequency']].head(10).to_string(index=False))


# create a column purchase_frequency_days
frequency_mapping = {
    'Fortnightly': 14,
    'Monthly': 30,
    'Quarterly': 90,
    'Yearly': 365,
    'Weekly': 7,
    'bi-weekly': 14,
    'every 3 months': 90,
    'Annually': 365,
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)

# print(df[['frequency_of_purchases','purchase_frequency_days']].head(10).to_string(index=False))


# print(df[['discount_applied','promo_code_used']].any())



# print((df['discount_applied'] == df['promo_code_used']).all())

# df = df.dropna(subset = ['promo_code_used'],axis=1)
df = df.drop('promo_code_used',axis=1)

# print(df.columns)
df.dropna()


# df = df.to_csv('customer_shopping_behavior_cleaned.csv', index=False)





# Rename the column in Python before pushing to SQL
df = df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})




from sqlalchemy import create_engine



# 2. Create a connection engine to your PostgreSQL database
# FIXED: Changed the '@' in your password to '%40' so the database engine understands it
engine = create_engine('postgresql://postgres:Salman%408926@localhost:5433/postgres')

# 3. Push the clean DataFrame straight to SQL
df.to_sql('data_project', engine, if_exists='replace', index=False)




