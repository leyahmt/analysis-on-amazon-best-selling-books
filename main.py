'''
print(df.head())
                                                Name  ...        Genre
0                      10-Day Green Smoothie Cleanse  ...  Non Fiction
1                                  11/22/63: A Novel  ...      Fiction
2            12 Rules for Life: An Antidote to Chaos  ...  Non Fiction
3                             1984 (Signet Classics)  ...      Fiction
4  5,000 Awesome Facts (About Everything!) (Natio...  ...  Non Fiction

[5 rows x 7 columns]

print(df.shape)                                      
(550, 7)

print(df.columns)                            
Index(['Name', 'Author', 'User Rating', 'Reviews', 'Price', 'Year', 'Genre'], dtype='str')

print(df.describe())             
       User Rating       Reviews       Price         Year
count   550.000000    550.000000  550.000000   550.000000
mean      4.618364  11953.281818   13.100000  2014.000000
std       0.226980  11731.132017   10.842262     3.165156
min       3.300000     37.000000    0.000000  2009.000000
25%       4.500000   4058.000000    7.000000  2011.000000
50%       4.700000   8580.000000   11.000000  2014.000000
75%       4.800000  17253.250000   16.000000  2017.000000
max       4.900000  87841.000000  105.000000  2019.000000
'''

#https://www.codedex.io/projects/analyze-spreadsheet-data-with-pandas-chatgpt

import pandas as pd
df=pd.read_csv('bestsellers.csv')
#DataFrame object-> to work with tabular data via pandas

print("PROJECT NAME: Analyzing Best Selling Amazon Books",
      "\nPROGRAMMING LANGUAGE: Python",
      "\nLIBRARY: pandas",
      "\nDATASET USED: Top 50 best selling books on Amazon from 2009 to 2019")

#DATA CLEANING FUNCTIONS
df.drop_duplicates(inplace=True)
#inplace set to true lets all changes to be made directly to the original dataframe obj
df.rename(columns={"Name":"Title","Year":"Publication Year","User Rating":"Rating"},inplace=True)
df["Price"]=df["Price"].astype(float)
#convert column to a float datatype to make it easier to work with
print("\nTHE DATASET - BESTSELLER BOOKS, HAS BEEN CLEANED!")

#SAVING THE CLEANED DATASET
df.to_csv("cleaned_bestsellers.csv",index=False)
print("\nTHE CLEANED DATASET HAS BEEN SAVED!")

#RUNNING THE ANALYSIS
print("\nRUNNING DATA ANALYSIS...")

#1. Analyzing author popularity
author_counts=df['Author'].value_counts()
print("\nTOP 10 AUTHORS:\n",author_counts.head(10))

#2. Average rating by genre
avg_rating_by_genre=df.groupby("Genre")["Rating"].mean()
print("\nAVERAGE RATING OF BOOKS, BY GENRE:\n",avg_rating_by_genre)

#3. Analyzing book popularity
top_rated_books=df.sort_values(by="Rating",ascending=False)[
    ["Title","Author","Genre","Rating"]].head(10)
print("\nTOP 10 HIGHEST-RATED BOOKS:\n",top_rated_books)

#4. Average price by genre
avg_price_by_genre=df.groupby("Genre")["Price"].mean()
print("\nAVERAGE PRICE BY GENRE:",avg_price_by_genre)

#EXPORTING THE RESULTS (for data sharing)
author_counts.head(10).to_csv("top10_authors.csv")
avg_rating_by_genre.to_csv("avg_rating_by_genre.csv")
top_rated_books.to_csv("top_rated_books.csv")
avg_price_by_genre.to_csv("avg_price_by_genre.csv")
print("\nTHE ABOVE DATASETS HAVE BEEN SAVED!")
