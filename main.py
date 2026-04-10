import pandas as pd
from matplotlib import pyplot as plt
import numpy as np
import seaborn as sns

plt.style.use('ggplot')

# load CSV file into dataframe
movie_data = pd.read_csv('rotten_tomatoes_movies.csv')

# SCATTER PLOT
# extrapolate data for plot 1
runtime = movie_data['runtime'] # x
critic_rating = movie_data['tomatometer_rating'] # y

# scatterplot it
plt.scatter(runtime, critic_rating, label=None, c=critic_rating, cmap="RdYlGn", linewidth=0, alpha=0.5)

# customize and save
plt.xlabel('Runtime')
plt.ylabel('Critic Rating')
plt.title('Runtime vs Critic Rating', fontweight='bold')
plt.savefig('plot1.png', bbox_inches='tight', pad_inches=0.4)
plt.close()

# LINE PLOT
# create new column with year only to compare more easily
movie_data['year'] = movie_data['original_release_date'].str[:4].astype(float)

series3 = movie_data['tomatometer_rating'].value_counts()
series4 = movie_data['audience_rating'].value_counts()

# calculate average ratings per year
yearly_ratings = movie_data.groupby('year').agg({
    'tomatometer_rating': 'mean',
    'audience_rating': 'mean'
}).reset_index()

# create figure
fig, ax = plt.subplots(figsize=(12, 6))

# plot two lines
critic_line = ax.plot(yearly_ratings['year'], yearly_ratings['tomatometer_rating'], label='Critic Rating', color='#ff61c2', linewidth=2.5, marker='o', markersize=6)
audience_line = ax.plot(yearly_ratings['year'], yearly_ratings['audience_rating'], 
label='Audience Rating', color='#4ECDC4', linewidth=2.5, marker='o', markersize=6)

# customize and save
ax.legend(loc='upper right', frameon=True, framealpha=0.95, shadow=True)
plt.xticks(rotation=0, ha='center') # rotate x-axis labels
plt.ylabel('Average Rating')
plt.xlabel('Year')
plt.title('Audience vs Critic Ratings Over Time', fontweight='bold')
plt.savefig('plot2.png', bbox_inches='tight', pad_inches=0.4)
plt.close()

# PIE CHART
# create series to view numbers
series = movie_data['tomatometer_status'].value_counts()
print(series)

# instiate variables for pie chart
vals = ['Certified Fresh', 'Fresh', 'Rotten']
percents = [(131/283), (62/283), (90/283)] # 283 movies total
colors = ['#1c8200', '#dede04', '#ad1400']
explode = (0.075, 0.075, 0.075) 

# customize and save
plt.pie(percents, labels=vals, colors=colors, autopct='%1.1f%%', explode=explode, shadow={'ox': -0.04, 'edgecolor': 'none', 'shade': 0.85}, startangle=90)
plt.title('Tomatometer Status', fontweight='bold')
plt.savefig('plot3.png', bbox_inches='tight', pad_inches=0.4)
plt.close()

# BAR CHART 1
# new df without the counts to use for average ratings only in these specfic genres
target_genres = ['Action & Adventure', 'Comedy', 'Kids & Family', 'Drama', 
                'Horror', 'Classics', 'Animation', 'Mystery & Suspense']

# genre extraction function
def get_primary_genre(genre_str):
    if pd.isna(genre_str):
        return None
    genres = [g.strip() for g in str(genre_str).split(',')]
    for genre in genres:
        if genre in target_genres:
            return genre
    return None

# process data and get average ratings
movie_data['primary_genre'] = movie_data['genres'].apply(get_primary_genre)
genre_rating = movie_data.groupby('primary_genre')['tomatometer_rating'].agg(['mean', 'count']).reset_index()
genre_rating = genre_rating[genre_rating['primary_genre'].isin(target_genres)]
genre_rating = genre_rating.sort_values('mean')

# create second df with popular genre types
genre_counts = {'Classics': 0, 'Animation': 0, 'Drama': 0, 'Kids & Family': 0, 'Horror': 0, 'Action & Adventure': 0, 'Mystery & Suspense': 0, 'Comedy': 0}

# count genres
for movie in movie_data['genres']:
    movie_genre = movie.split(',', 1)[0].strip()
    if movie_genre in genre_counts:
        genre_counts[movie_genre] +=1

# create new df from genre counts
genre_df = pd.DataFrame(list(genre_counts.items()), columns=['Genre', 'Count'])
filtered_genres = genre_df.sort_values('Count')

# customize 
plt.figure(figsize=(12, 6))
plt.legend(loc='lower right')
plt.xticks(rotation=45, ha='right') # rotate x-axis labels
plt.xlabel('Amount of Movies/Average Rating')
plt.title('Movie Genre Popularity vs Rating', fontweight='bold')

# plot both bars
plt.barh(genre_rating['primary_genre'], genre_rating['mean'], color='#ffade9', label='Rating Percent', alpha=0.7)
plt.barh(filtered_genres['Genre'], filtered_genres['Count'], color='#a5e0ff', label='Popularity Percent')

# Rating labels
for i, v in enumerate(genre_rating['mean']):
    plt.text(v, i, f'{v:.1f}%', va='center', ha='left', color='#d3009a')
# Count labels
for i, count in enumerate(reversed(genre_df['Count'])):
    plt.text(count, i, str(count), va='center', ha='right', color='darkblue')

plt.savefig('plot4.png', bbox_inches='tight', pad_inches=0.4)
plt.close()

# BAR CHART 2
series2 = movie_data['production_company'].value_counts().head(15)
series2 = series2.sort_values(ascending=True)

# create list of colors for the bars
colors3 = ['#fbb4ae', '#b3cde3', '#ccebc5', '#decbe4', '#fed9a6', '#ffffcc', '#e5d8bd', '#fddaec', '#f2f2f2', '#b3e2cd', '#fdcdac', '#cbd5e8', '#f4cae4', '#e6f5c9', '#fff2ae']

# create bar plot
plt.figure(figsize=(12, 6))
series2.plot.barh(label=None, color=colors3)

# customize and save
plt.xticks(rotation=0, ha='center') # rotate x-axis labels
plt.ylabel('Production Companies')
plt.xlabel('Amount of Movies')
plt.title('Production Companies with the Most Movies', fontweight='bold')
plt.savefig('plot5.png', bbox_inches='tight', pad_inches=0.4)
plt.close()

# FRANCHISES
# get all movie titles
titles = movie_data['movie_title'].tolist()

# dictionary to store movies with shared words
shared_titles = {}

# find movies with shared words
for title in titles:
    words = title.lower().split()
    for word in words: # exclude filler words
        if word not in ['&', '-', 'iv', 'i', 'ii', 'v', 'iii', '2', '3', '4', '5', '6', 'the', 'a', 'an', 'and', 'or', 'in', 'on', 'at', 'to', 'for', 'of', 'saga', 'with', 'part', 'man', 'men', 'movie', 'mr.', 'new', 'last', 'it', 'home', 'kids', 'first', 'cop', 'american', 'all', '1', '2:']:
            if word not in shared_titles:
                shared_titles[word] = []
            shared_titles[word].append(title)

# print movies that share words to find the franchises
for word in sorted(shared_titles.keys()):  # sort alphabetically
    if len(shared_titles[word]) >= 3:  # only print if word appears in 3 or more movies
        print(f"\nMovies containing '{word}':")
        for movie in shared_titles[word]:
            print(f"- {movie}")
    
# create a dict from the values printed
franchises = {
    'Harry Potter': 'harry potter',
    'Star Wars': 'star wars:',
    'Avengers': ['avengers', 'captain america', 'iron man', 'spider-man', 'thor', 'marvel'],
    'Fast & Furious': ['fast', 'furious'],
    'Twilight': 'twilight',
    'Hunger Games': 'hunger games',
    'High School Musical': 'high school musical',
    'Jurassic': 'jurassic', 
    'X-Men': ['x-men', 'x-men:'],
    'Home Alone': 'home alone',
    'Spy Kids': 'spy kids',
    'Men in Black': 'men in black',
    'Bourne': 'bourne',
    'Maze Runner': ['maze runner', 'maze runner:'],
    'Rocky': 'rocky',
    'Ocean': "ocean's",
    'Star Trek': ['star trek', 'star trek:']
}

# Function to count movies in each franchise
def count_franchise_movies(movies_df, franchise_dict):
    counts = {}
    for franchise, keywords in franchise_dict.items():
        if isinstance(keywords, str):
            keywords = [keywords]
        # Count movies that contain any of the franchise keywords
        count = 0
        for keyword in keywords:
            count += movies_df['movie_title'].str.lower().str.contains(keyword.lower()).sum()
        counts[franchise] = count
    return counts

# Get the counts
franchise_counts = count_franchise_movies(movie_data, franchises)

# Print the counts to see the data
for franchise, count in franchise_counts.items():
    if count > 0:  # Only show franchises that have movies in our dataset
        print(f"{franchise}: {count}")

# Sort franchises by number of movies in descending order
sorted_franchises = dict(sorted(franchise_counts.items(), key=lambda x: x[1],))

# Create the bar chart
plt.figure(figsize=(15, 8))  # Set figure size (width, height)
plt.barh(sorted_franchises.keys(), sorted_franchises.values(), color=colors3)

# customize and save
plt.xticks(rotation=0, ha='center') # rotate x-axis labels
plt.ylabel('Names of Franchises')
plt.xlabel('Amount of Movies')
plt.title('Franchises with the Most Movies', fontweight='bold')
plt.savefig('plot6.png', bbox_inches='tight', pad_inches=0.4)
plt.close()


# TABLE FOR GRAPH
# create data for 8x2 table
data = [ ['Classics', '4%'], ['Animation', '6%'], ['Drama', '13%'], ['Kids & Family', "1%"], ['Horror', '1%'], ['Action & Adventure', '46%'], ['Mystery & Suspense', '1%'], ['Comedy', '20%'] ]

# Create figure and axis
fig, ax = plt.subplots(figsize=(8, 8))

# Create the table
table = ax.table(cellText=data, loc='center', cellLoc='center', colWidths=[0.28, 0.08])

# customize and save
ax.axis('off')
table.scale(1.2, 1.5)
plt.savefig('plot7.png', bbox_inches='tight', pad_inches=0.4)
plt.close()
