# 🎵 Spotify Music Recommendation System

A **content-based music recommendation system** with popularity awareness, featuring a Spotify-inspired user interface built with Streamlit.

## 🎯 Features

- **Content-Based Filtering**: Recommendations based on audio features and metadata similarity
- **Popularity Integration**: Hybrid approach combining content similarity with track popularity
- **Spotify-Inspired UI**: Dark theme with green accents and embedded track players
- **Real-time Recommendations**: Fast inference using precomputed similarity matrices
- **Duplicate Prevention**: Smart filtering to avoid recommending multiple versions of the same track
- **Interactive Interface**: User-friendly selection with customizable recommendation count

## 🚀 Live Demo

🔗 https://spotify-music-recommender-007.streamlit.app/

## 📸 Screenshots

![App Interface](assets/preview1.png)
*Main interface with song selection and recommendations*

![Recommendations](assets/preview2.png)
![Recommendations](assets/preview3.png)
*Personalized music recommendations with Spotify embeds*

## 🛠️ How It Works

1. **Feature Engineering**: Audio features normalized and categorical data one-hot encoded
2. **Similarity Calculation**: Cosine similarity computed between all track feature vectors  
3. **Hybrid Scoring**: Content similarity combined with popularity scores using weighted approach
4. **Smart Filtering**: Duplicate track names removed and top-N recommendations selected

## 🏗️ Tech Stack

- **Backend**: Python, Pandas, Numpy, Scikit-learn
- **Frontend**: Streamlit with custom CSS styling
- **ML Pipeline**: Content-based filtering with cosine similarity
- **Data Storage**: CSV files and joblib for model persistence

## 📁 Project Structure

```
spotify-music-recommendation/
├── assets/
│   ├── preview1.png
│   ├── preview2.png
│   └── preview3.png
├── spotify_app.py                                  # Main Streamlit application
├── spotify_cleaned.csv                             # Processed dataset
├── hybrid_matrix.joblib                            # Precomputed similarity matrix
├── requirements.txt                                # Python dependencies
├── spotify_music_recommendation_system.ipynb       # Data analysis and model training
└── README.md
```

## 🔧 Installation & Usage

### Prerequisites
- Python 3.9 or higher
- pip package manager

### Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/adeel-iqbal/spotify-music-recommendation-system.git
   cd spotify-music-recommendation-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run spotify_app.py
   ```

5. **Open your browser** to `http://localhost:8501`

## 📊 Dataset Information

- **Source**: Spotify track data with audio features
- **Size**: 4,674 unique tracks after cleaning
- **Target**: Track popularity scores (0-100)

### Key Features Used:
- **Audio Features**: Energy, danceability, valence, tempo, loudness, etc.
- **Metadata**: Artist name, playlist genre
- **Target**: Track popularity for hybrid scoring

## ⚙️ Model Details

- **Algorithm**: Hybrid content-based filtering with popularity weighting
- **Similarity Metric**: Cosine similarity
- **Preprocessing**: MinMax scaling for numerical features
- **Encoding**: One-hot encoding for categorical features
- **Hybrid Weight**: 70% content similarity + 30% popularity

## 🚀 Future Enhancements

- [ ] Add collaborative filtering for hybrid recommendations
- [ ] Implement user profile creation and personalization
- [ ] Include more diverse audio features and metadata
- [ ] Add playlist generation functionality
- [ ] Integrate with Spotify API for real-time data

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/enhancement`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/enhancement`)
5. Create a Pull Request

## 🙏 Acknowledgments

- Spotify for inspiration and track data structure
- Streamlit community for UI components
- Scikit-learn for machine learning algorithms

## 👤 Author

**Adeel Iqbal**
- GitHub: [@adeel-iqbal](https://github.com/adeel-iqbal)
- LinkedIn: [Adeel Iqbal](https://www.linkedin.com/in/adeeliqbalmemon/)
- Email: adeelmemon096@yahoo.com

---

⭐ **If you found this project helpful, please give it a star!**
