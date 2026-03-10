import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv(r'F:\Pandas Learning Journey\netflix_titles.csv')
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.isnull().sum())

sns.countplot(x = 'type', data=df, palette='Set2')
plt.title('Distribution of Movies and TV Shows')
plt.show()

plt.figure(figsize=(12,5))
sns.countplot(x = 'release_year', data=df)
plt.xticks(rotation=90)
plt.title('Distribution of Titles by Release Year')
plt.show()

df['country'].value_counts().head(10).plot(kind='bar')
plt.title('Top 10 Countries with Most Titles')
plt.xlabel('Country')
plt.ylabel('Number of Titles')
plt.show()

df["listed_in"].value_counts().head(10).plot(kind='bar')
plt.title('Top 10 Genres')
plt.xlabel('Genre')
plt.ylabel('count')
plt.show()

sns.countplot(x = 'rating', data=df)
plt.title('Distribution of Ratings')
plt.xticks(rotation=45)
plt.show()

df['duration'].value_counts().head(10).plot(kind='bar')
plt.title('Top 10 Durations')
plt.show()