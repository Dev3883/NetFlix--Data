import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv(r"C:\Users\deven\Downloads\netflix_titles.csv")


df['director'] = df['director'].fillna('unknown')
df['country'] = df['country'].fillna('unknown')
df['rating'] = df['rating'].fillna('Not Rated')


df = df.dropna(subset=['date_added'])


df = df.drop_duplicates()

df['date_added'] = pd.to_datetime(df['date_added'].str.strip(), format='mixed')


df['Year_added'] = df['date_added'].dt.year


print("--- Type Counts ---")
print(df['type'].value_counts())
print("\n--- Data Info After Cleaning ---")
print(df.info())



df['type'].value_counts().plot(kind='bar', color=['skyblue', 'salmon'])

plt.title('Movies vs TV Shows')
plt.xlabel('Category')
plt.ylabel('Count')
plt.show()

df['Year_added'].value_counts().sort_index().plot()
plt.title('Content Growth')
plt.xlabel('Category')
plt.ylabel('Count')
plt.show()


df['type'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Movies vs TV Shows Distribution")
plt.ylabel('')
plt.show()


top_countries = df['country'].value_counts().head(10)

top_countries.plot(kind='bar')
plt.title("Top 10 Countries with Most Content")
plt.xlabel("Country")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()




df['duration_num'] = df['duration'].str.extract(r'(\d+)')
df['is_movie']=df['type'].apply(lambda x:1 if x == 'Movie'else 0)

df.to_csv(r"E:\My Project\Internship Project\Netflix 1.py", index=False)
