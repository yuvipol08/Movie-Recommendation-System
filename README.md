# 🎬 Movie Recommendation System

A content-based movie recommendation system built using Python, scikit-learn, and pandas. This system recommends movies based on their features like genres, keywords, cast, crew, and director using TF-IDF vectorization and cosine similarity.

## 📋 Table of Contents
- [Features](#features)
- [Dataset](#dataset)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features
- **Content-based filtering**: Recommends movies based on movie features
- **Text similarity**: Uses TF-IDF vectorization for text analysis
- **Cosine similarity**: Calculates similarity between movies
- **Interactive recommendations**: Get personalized movie suggestions
- **Comprehensive dataset**: Includes movie metadata like cast, crew, genres, keywords

## 📊 Dataset
The system uses a comprehensive movie dataset (`MovieData.csv`) with the following features:
- **24 columns** including:
  - Basic info: title, overview, genres, keywords
  - Cast and crew information
  - Financial data: budget, revenue
  - Ratings: vote_average, vote_count
  - Release information: release_date, status
  - Production details: production_companies, director

**Sample movies in dataset:**
- Avatar (2009)
- Pirates of the Caribbean: At World's End
- Spectre
- The Dark Knight Rises
- John Carter
- And many more...

## 🚀 Installation

### Prerequisites
- Python 3.7+
- Jupyter Notebook (optional, for running the notebook)

### Required Libraries
```bash
pip install numpy pandas scikit-learn difflib
```

### Clone the Repository
```bash
git clone https://github.com/yourusername/movie-recommendation-system.git
cd movie-recommendation-system
```

## 💻 Usage

### Method 1: Jupyter Notebook
1. Open the Jupyter notebook:
   ```bash
   jupyter notebook Movie-Recommendation-System-Jupyter.ipynb
   ```
2. Run all cells to load the data and create the recommendation system
3. Use the recommendation function to get movie suggestions

### Method 2: Python Script
```python
import numpy as np
import pandas as pd
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load the dataset
movies_data = pd.read_csv('MovieData.csv')

# [Add the complete implementation from your notebook here]
```

### Getting Recommendations
```python
# Example usage
movie_name = input('Enter your favourite movie name: ')
# The system will find similar movies and recommend them
```

## 🔧 How It Works

1. **Data Loading**: Loads movie data from CSV file
2. **Feature Engineering**: Combines relevant text features (genres, keywords, cast, crew, director)
3. **TF-IDF Vectorization**: Converts text features into numerical vectors
4. **Similarity Calculation**: Uses cosine similarity to find similar movies
5. **Recommendation Generation**: Returns top similar movies based on user input

### Algorithm Flow:
```
User Input → Feature Extraction → TF-IDF Vectorization → Cosine Similarity → Movie Recommendations
```

## 🛠️ Technologies Used
- **Python**: Core programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical operations
- **Scikit-learn**: Machine learning library
  - TfidfVectorizer: Text feature extraction
  - Cosine similarity: Similarity calculation
- **Difflib**: String matching for movie name suggestions
- **Jupyter Notebook**: Interactive development environment

## 📁 Project Structure
```
movie-recommendation-system/
│
├── Movie-Recommendation-System-Jupyter.ipynb  # Main notebook
├── MovieData.csv                              # Dataset
├── README.md                                  # Project documentation
├── requirements.txt                           # Python dependencies
├── .gitignore                                 # Git ignore file
└── LICENSE                                    # License file
```

## 🎯 Key Components

### Data Features Used:
- **Genres**: Movie categories (Action, Drama, Comedy, etc.)
- **Keywords**: Descriptive tags and themes
- **Cast**: Main actors and actresses
- **Crew**: Directors, producers, writers
- **Director**: Primary director information

### Similarity Metrics:
- **TF-IDF**: Term Frequency-Inverse Document Frequency
- **Cosine Similarity**: Measures cosine of angle between vectors

## 📈 Performance
The system provides recommendations based on content similarity, making it effective for:
- Finding movies with similar themes
- Discovering movies by favorite actors/directors
- Exploring movies within preferred genres

## 🤝 Contributing
Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Ideas for Contribution:
- Add collaborative filtering
- Implement a web interface
- Add more sophisticated NLP techniques
- Include user rating predictions
- Add movie poster integration

## 📝 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Links
- [Dataset Source](https://drive.google.com/file/d/1mPYt8BaLjTVHG2lkNA4SaGnhr4Zgolk8/view?usp=drive_link)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Pandas Documentation](https://pandas.pydata.org/)

## 📞 Contact
- GitHub: [@yuvipol08](https://github.com/yuvipol08)
- Email: yuvrajvpol882003@gmail.com

---

⭐ **Star this repository if you found it helpful!**