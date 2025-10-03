🎬 Movie Recommendation System

A machine learning-based web app that recommends movies similar to the one you like.
Built using Python, Scikit-learn, Streamlit, and Pandas.

🚀 Features

Recommends similar movies based on content (genres, keywords, cast, etc.).

Interactive Streamlit web app.

Uses cosine similarity for recommendations.

Pre-processed dataset of ~5000 movies.

movie-recommendation-system/
│── app.py                # Streamlit app
│── Movie_Recommendation.ipynb  # Notebook (data preprocessing + model)
│── requirements.txt       # Dependencies
│── setup.py               # Setup file (optional)
│── README.md              # Project documentation
│── artifacts/
│    ├── movie_list.pkl
│    ├── similarity.pkl
│── data/
     ├── movies.csv
     ├── ratings.csv


📊Dataset

Movies dataset contains information like title, genres, cast, crew, overview.

If dataset is large, download it from Kaggle


### Download Artifacts
The `similarity.pkl` file is too large for GitHub.  
Please download it from [Google Drive Link](https://drive.google.com/drive/folders/1aEet0HaaTyp_hlXKay2Ic09T2h03LIXQ?usp=drive_link).  
After downloading, place it inside the `artifacts/` folder:
