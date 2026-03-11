# Movie Recommendation System

This project builds a movie recommendation system using machine learning techniques. It recommends movies to users based on similarity between movies and user ratings.

---

## Features
- Data preprocessing
- Collaborative filtering
- Cosine similarity algorithm
- Movie recommendation engine

---

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit

---

## Dataset
This project uses the **MovieLens dataset**, a popular dataset for recommendation system research.

Dataset source:
https://grouplens.org/datasets/movielens/

---

## Project Structure
movie-recommendation-system  
│  
├── data  
│   ├── movies.csv  
│   └── ratings.csv  
│  
├── src  
│   ├── preprocess.py  
│   ├── model.py  
│   └── recommend.py  
│  
├── app.py  
├── requirements.txt  
└── README.md  

---

## How to Run the Project

1. Install required libraries

pip install -r requirements.txt

2. Run the program

python app.py

3. Enter a movie name to get recommendations.

---

## Example Output

Input:
Toy Story (1995)

Recommended Movies:
Toy Story (1999)  
A Bug's Life (1998)  
Finding Nemo (2003)  
Monsters Inc (2001)

---

## Future Improvements
- Web interface using Streamlit
- Deep learning recommendation model
- Movie poster integration