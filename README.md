---

## 📽️ IMDb Movie Ratings Dashboard

This project analyzes a movie dataset using Python and visualizes key insights like ratings distribution, top-rated movies, and best genres.
A **Streamlit dashboard** is created to interactively explore the dataset with visualizations and statistics.

---

### 🔧 Tech Stack

| Tool                     | Purpose                       |
| ------------------------ | ----------------------------- |
| **Python**               | Data processing & analysis    |
| **Pandas / NumPy**       | Cleaning & summary statistics |
| **Matplotlib / Seaborn** | Data visualization            |
| **Streamlit**            | Dashboard UI                  |

---

### 📂 Features

✔ Clean and preprocess IMDb movie dataset
✔ Summary statistics (Mean, Median, Mode)
✔ Rating distribution plots (Histogram + Box Plot)
✔ Top-rated movies based on vote count
✔ Genre-wise rating comparison
✔ Interactive dashboard UI

---

### 📁 Folder Structure

```
movie-ratings-analysis/
│── app.py                # Streamlit dashboard code
│── IMDB-Movie-Data.csv   # Dataset
│── README.md             # Documentation
│── requirements.txt      # Dependencies
```

---

### 🚀 How to Run the Project

#### 1. Clone the repository

```bash
git clone https://github.com/kavi3006/movie-ratings-analysis.git
cd movie-ratings-analysis
```

#### 2. Install required packages

```bash
pip install -r requirements.txt
```

`requirements.txt` example:

```
streamlit
pandas
numpy
matplotlib
seaborn
```

#### 3. Run Streamlit App

```bash
streamlit run app.py
```

---

### 📊 Dashboard Highlights

| Section           | Output                                 |
| ----------------- | -------------------------------------- |
| **Summary Stats** | Mean, Median, Mode of ratings          |
| **Plots**         | Histogram + Boxplot                    |
| **Top Movies**    | Highest rated movies with votes filter |
| **Top Genres**    | Bar chart of highest avg rating genres |

---

### 📝 Dataset

* You can use any IMDb rating dataset
* Ensure CSV contains at least: `Title`, `Rating`, `Genre`, `Votes`

---

### 🔮 Future Enhancements

* Add movie search and filtering
* Wordcloud of most common genres
* Add runtime vs rating analysis
* Recommendation system integration

---

### 🙌 Contributions

Feel free to fork, improve and create pull requests. Suggestions are welcome!

---
