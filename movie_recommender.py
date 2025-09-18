#!/usr/bin/env python3
"""
Movie Recommendation System
A content-based movie recommendation system using TF-IDF and cosine similarity.
"""

import numpy as np
import pandas as pd
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import warnings
warnings.filterwarnings('ignore')

class MovieRecommendationSystem:
    def __init__(self, data_path='MovieData.csv'):
        """Initialize the movie recommendation system."""
        self.data_path = data_path
        self.movies_data = None
        self.tfidf_vectorizer = None
        self.feature_vectors = None
        self.load_data()
        self.prepare_features()

    def load_data(self):
        """Load movie data from CSV file."""
        try:
            self.movies_data = pd.read_csv(self.data_path)
            print(f"Dataset loaded successfully! Shape: {self.movies_data.shape}")
            print(f"Columns: {list(self.movies_data.columns)}")
        except FileNotFoundError:
            print(f"Error: {self.data_path} not found!")
            return None

    def prepare_features(self):
        """Prepare features for similarity calculation."""
        # Select features for recommendation
        selected_features = ['genres', 'keywords', 'tagline', 'cast', 'director']

        # Fill missing values
        for feature in selected_features:
            self.movies_data[feature] = self.movies_data[feature].fillna('')

        # Combine all features into a single text feature
        self.movies_data['combined_features'] = (
            self.movies_data['genres'] + ' ' +
            self.movies_data['keywords'] + ' ' +
            self.movies_data['tagline'] + ' ' +
            self.movies_data['cast'] + ' ' +
            self.movies_data['director']
        )

        # Create TF-IDF vectors
        self.tfidf_vectorizer = TfidfVectorizer()
        self.feature_vectors = self.tfidf_vectorizer.fit_transform(self.movies_data['combined_features'])

        print("Features prepared successfully!")

    def get_similarity_scores(self, movie_index):
        """Calculate similarity scores for a given movie."""
        similarity = cosine_similarity(self.feature_vectors[movie_index], self.feature_vectors)
        return similarity[0]

    def find_closest_title(self, movie_name):
        """Find the closest movie title to the user input."""
        all_titles = self.movies_data['title'].tolist()
        closest_matches = difflib.get_close_matches(movie_name, all_titles)

        if closest_matches:
            return closest_matches[0]
        else:
            return None

    def recommend_movies(self, movie_name, num_recommendations=10):
        """Recommend movies based on a given movie name."""
        # Find the closest movie title
        closest_title = self.find_closest_title(movie_name)

        if not closest_title:
            print(f"No close match found for '{movie_name}'. Please try another movie.")
            return []

        print(f"Finding recommendations for: {closest_title}")

        # Get the index of the movie
        movie_index = self.movies_data[self.movies_data.title == closest_title].index[0]

        # Calculate similarity scores
        similarity_scores = self.get_similarity_scores(movie_index)

        # Get indices of movies sorted by similarity (excluding the movie itself)
        similar_movies_indices = similarity_scores.argsort()[::-1][1:num_recommendations+1]

        # Get recommended movies
        recommendations = []
        print(f"\nTop {num_recommendations} movies similar to '{closest_title}':")
        print("-" * 60)

        for i, index in enumerate(similar_movies_indices, 1):
            movie_title = self.movies_data.iloc[index]['title']
            similarity_score = similarity_scores[index]
            genre = self.movies_data.iloc[index]['genres']
            year = str(self.movies_data.iloc[index]['release_date'])[:4] if pd.notna(self.movies_data.iloc[index]['release_date']) else 'N/A'
            rating = self.movies_data.iloc[index]['vote_average']

            print(f"{i:2d}. {movie_title} ({year})")
            print(f"    Genre: {genre}")
            print(f"    Rating: {rating}/10 | Similarity: {similarity_score:.3f}")
            print()

            recommendations.append({
                'title': movie_title,
                'year': year,
                'genre': genre,
                'rating': rating,
                'similarity_score': similarity_score
            })

        return recommendations

    def get_movie_info(self, movie_name):
        """Get detailed information about a specific movie."""
        closest_title = self.find_closest_title(movie_name)

        if not closest_title:
            print(f"No close match found for '{movie_name}'.")
            return None

        movie_info = self.movies_data[self.movies_data.title == closest_title].iloc[0]

        print(f"\nMovie Information: {closest_title}")
        print("-" * 50)
        print(f"Title: {movie_info['title']}")
        print(f"Release Date: {movie_info['release_date']}")
        print(f"Genre: {movie_info['genres']}")
        print(f"Director: {movie_info['director']}")
        print(f"Cast: {movie_info['cast']}")
        print(f"Rating: {movie_info['vote_average']}/10")
        print(f"Runtime: {movie_info['runtime']} minutes")
        print(f"Budget: ${movie_info['budget']:,}")
        print(f"Revenue: ${movie_info['revenue']:,}")
        print(f"Overview: {movie_info['overview']}")

        return movie_info.to_dict()

def main():
    """Main function to run the recommendation system."""
    print("🎬 Movie Recommendation System")
    print("=" * 50)

    # Initialize the recommendation system
    recommender = MovieRecommendationSystem()

    if recommender.movies_data is None:
        print("Failed to load data. Please check your CSV file.")
        return

    while True:
        print("\nOptions:")
        print("1. Get movie recommendations")
        print("2. Get movie information")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == '1':
            movie_name = input("\nEnter your favorite movie name: ").strip()
            if movie_name:
                num_recs = input("Number of recommendations (default 10): ").strip()
                num_recs = int(num_recs) if num_recs.isdigit() else 10
                recommender.recommend_movies(movie_name, num_recs)
            else:
                print("Please enter a valid movie name.")

        elif choice == '2':
            movie_name = input("\nEnter movie name for information: ").strip()
            if movie_name:
                recommender.get_movie_info(movie_name)
            else:
                print("Please enter a valid movie name.")

        elif choice == '3':
            print("\nThank you for using the Movie Recommendation System!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
