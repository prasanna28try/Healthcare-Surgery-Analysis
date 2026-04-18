import pandas as pd
from datetime import date
path = 'D:\T4Teq\My Projects\Healthcare Surgery Analysis\messy_healthcare_surgeries_2022_2025.csv'.replace('/','//')
df = pd.read_csv(path)

df.info()

df.describe()

df.columns = df.columns.str.lower().str.replace(' ','_')
print(df.columns)

null = df.isnull().sum()
print(null)

df['cost'] = df.groupby('surgery_category')['cost'].transform(lambda x: x.fillna(x.median()))
print(df['cost'])
df['patient_satisfaction'] = df.groupby('surgery_category')['patient_satisfaction'].transform(lambda x: x.fillna(x.median()))
print(df['patient_satisfaction'])

df['cost'] = df['cost'].abs()
print(df['cost'])

date = df['surgery_date']
df['surgery_date'] = pd.to_datetime(date, format='mixed').dt.strftime('%d-%m-%Y')
print(df)

df['length_of_stay'] = df['length_of_stay'].replace('ten',10)
print(df['length_of_stay'])

str_proper = ['hospital','surgery_category','insurance_covered','region']
for col in str_proper:
    df[col] = df[col].astype(str).str.title()

print(df[str_proper].head())

df.to_csv('D:\T4Teq\My Projects\Healthcare Surgery Analysis\output.csv')
'''
from sqlalchemy import create_engine
username = 'root'
password = 'root'
host = 'localhost'
port = '3306'
database = 'healthcare_analysis'

engine = create_engine(f'mysql+pymysql://{username}:{password}@{host}:{port}/{database}')

table_name = 'surgery'
df.to_sql(table_name, engine, if_exists='replace', index=False)

pd.read_sql('select * from surgery limit 5;', engine)'''
