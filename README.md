# SmartShop AI – AI-Based E-Commerce Assistant

SmartShop AI is a beginner-friendly AI-powered e-commerce assistant that helps users discover products, get personalized recommendations, compare products, filter products according to their budget, and analyze customer review sentiment.

The project combines Machine Learning, Natural Language Processing (NLP), Python, FastAPI, Streamlit, and MySQL to demonstrate how AI can improve the online shopping experience.

## Key Features

- **Product Search:** Find products using TF-IDF and cosine similarity.
- **Product Recommendations:** Discover similar products using content-based filtering.
- **Budget Filtering:** Find products within a specified budget and category.
- **Product Comparison:** Compare product brands, prices, categories, and ratings.
- **Review Sentiment Analysis:** Classify customer reviews as positive, negative, or neutral.
- **Interactive Web Interface:** Use the application through a Streamlit dashboard.

## Technologies Used

- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **NLP:** TF-IDF, Cosine Similarity
- **Data Analysis:** Pandas, NumPy
- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Database:** MySQL
- **Visualization:** Matplotlib, Seaborn
- **Version Control:** Git and GitHub

## Project Structure

SmartShop-AI/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── data_analysis.py
│   └── eda.py
│
├── frontend/
│   └── app.py
│
├── ml_models/
│   ├── __init__.py
│   ├── product_search.py
│   ├── recommendation.py
│   ├── budget_filter.py
│   ├── product_comparison.py
│   └── sentiment_analysis.py
│
├── data/
│   ├── products.csv
│   └── reviews.csv
│
├── notebooks/
├── tests/
├── .gitignore
├── requirements.txt
├── README.md
└── .env (created locally, not uploaded)


## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Harsha1562/SmartShop-AI.git
cd SmartShop-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure MySQL

Create a MySQL database:

```sql
CREATE DATABASE smartshop_ai;
```

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=smartshop_ai
```

Replace `your_mysql_password` with your local MySQL password. Never upload your `.env` file to GitHub.

### 5. Run the FastAPI backend

Open a terminal in the project root:

```bash
python -m uvicorn backend.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 6. Run the Streamlit frontend

Open a second terminal, activate the virtual environment, and run:

```bash
python -m streamlit run frontend/app.py
```

The application will open in your browser at:

http://localhost:8501

## Machine Learning Methodology

### 1. Product Search
- Converts product information into numerical features using TF-IDF.
- Uses cosine similarity to rank products according to the user's search query.

### 2. Product Recommendation
- Uses product names, categories, brands, and descriptions.
- Calculates similarity between products using TF-IDF and cosine similarity.
- Recommends products with similar content.

### 3. Budget Filtering
- Filters products according to the user's maximum budget.
- Supports optional product category filtering.

### 4. Sentiment Analysis
- Uses TF-IDF with unigram and bigram features.
- Trains a Logistic Regression classification model.
- Classifies reviews into positive, negative, and neutral categories.

## Current Limitations

- Uses a small sample product dataset for demonstration.
- Sentiment analysis uses a very small manually labelled dataset and is not suitable for reliable real-world predictions.
- Product search and recommendations use text similarity rather than advanced semantic models.
- MySQL connection is implemented and tested separately; the current search and ML features primarily read CSV datasets.
- The application is an MVP and requires further testing and improvements before production deployment.

## Future Improvements

- Integrate a larger real-world e-commerce dataset.
- Improve sentiment analysis using a larger labelled dataset.
- Integrate a conversational AI shopping chatbot.
- Connect product search and recommendations directly to MySQL.
- Add user authentication and shopping history.
- Deploy the application online.

## Project Status

Developed as a machine learning portfolio project and currently implemented as a functional MVP using sample product and review datasets.
