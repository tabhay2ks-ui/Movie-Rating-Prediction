# 🎬 CinePred – Movie Rating Prediction

**CinePred** is a Machine Learning project that predicts Indian movie ratings using movie-related features such as release year, duration, genre, number of votes, director, and actors.

The project uses a tuned **Random Forest Regressor** trained on the IMDb Movies India dataset. An interactive web application built with **Streamlit** allows users to enter movie details and receive an estimated rating on a scale of 0–10.

## 🚀 Live Demo

[View CinePred Live](ADD_YOUR_STREAMLIT_APP_URL_HERE)

## 📌 Project Overview

The main objective of this project is to explore how Machine Learning regression algorithms can be used to estimate movie ratings based on different movie characteristics.

The project covers the complete Machine Learning workflow, including:

- Data collection and cleaning
- Exploratory Data Analysis (EDA)
- Feature engineering
- Data preprocessing
- Model training and comparison
- Hyperparameter tuning
- Model evaluation
- Model serialization
- Streamlit web application development

## ✨ Features

- Predict movie ratings using a trained Random Forest model.
- Interactive Streamlit dashboard with a cinematic user interface.
- Input form for movie details, cast, and crew.
- Automated numerical and categorical preprocessing.
- Handles previously unseen categorical values.
- Visual representation of predicted ratings.
- Displays model performance metrics.
- Provides information about the prediction and underlying ML model.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Exploratory data visualization |
| Scikit-learn | Machine Learning and preprocessing |
| Random Forest Regressor | Final prediction algorithm |
| Joblib | Model serialization |
| Jupyter Notebook | Model development and experimentation |
| Streamlit | Interactive web application |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
MOVIE RATING PREDICTION/
│
├── dataset/
│   ├── IMDb Movies India.csv
│   └── IMDb_Movies_India_Cleaned.csv
│
├── models/
│   └── movie_rating_prediction_model.pkl
│
├── app.py
│
├── Data_analyzing.ipynb
├── Data_Cleaning_and_Preprocessing.ipynb
├── Data_Preprocessing_and_model_training.ipynb
├── Exploratory_Data_Analysis.ipynb
├── Feature_Engineering.ipynb
│
├── movie_preprocessor.pkl
│
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** The `.ipynb_checkpoints/` directory contains automatically generated Jupyter Notebook checkpoints and is excluded from Git tracking.

## 📊 Dataset

This project uses the **IMDb Movies India** dataset.

The dataset contains information about Indian movies, including:

| Feature | Description |
|---|---|
| Name | Movie title |
| Year | Movie release year |
| Duration | Movie duration in minutes |
| Genre | Movie genre |
| Rating | IMDb movie rating |
| Votes | Number of IMDb votes |
| Director | Movie director |
| Actor 1 | First actor |
| Actor 2 | Second actor |
| Actor 3 | Third actor |

The original dataset is stored in:

`dataset/IMDb Movies India.csv`

The cleaned dataset is stored in:

`dataset/IMDb_Movies_India_Cleaned.csv`

## 🔄 Machine Learning Workflow

### 1. Data Cleaning and Preprocessing

- Loaded the original IMDb Movies India dataset.
- Removed duplicate records.
- Handled missing values.
- Removed records without movie ratings.
- Converted numerical columns into appropriate data types.
- Prepared the cleaned dataset for analysis and modeling.

### 2. Exploratory Data Analysis

Performed exploratory analysis to understand:

- Movie rating distributions.
- Genre distributions.
- Movie release year trends.
- Duration patterns.
- Vote distributions.
- Relationships between movie features and ratings.

### 3. Feature Engineering

- Selected relevant features for prediction.
- Excluded the movie name from model inputs.
- Applied logarithmic transformation to the Votes feature.
- Prepared numerical and categorical features.

### 4. Data Preprocessing

Used a Scikit-learn preprocessing pipeline.

**Numerical features:**
- Median imputation
- StandardScaler

**Categorical features:**
- Most-frequent imputation
- One-Hot Encoding
- Handling of previously unseen categories

### 5. Model Training and Comparison

Experimented with multiple regression algorithms:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

Random Forest achieved the best performance among the compared models.

### 6. Hyperparameter Tuning

Applied `RandomizedSearchCV` with 5-fold cross-validation to optimize the Random Forest model.

### 7. Model Evaluation

Evaluated the final model using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

### 8. Deployment

Saved the trained model using Joblib and integrated it into a Streamlit application for interactive predictions.

## 🤖 Final Model

**Algorithm:** Random Forest Regressor

Best hyperparameters:

| Parameter | Value |
|---|---:|
| n_estimators | 400 |
| max_depth | None |
| min_samples_split | 10 |
| min_samples_leaf | 1 |
| max_features | 0.6 |

The complete preprocessing and prediction pipeline is saved in:

`models/movie_rating_prediction_model.pkl`

## 📈 Model Performance

The final tuned Random Forest model achieved the following results on the test dataset:

| Evaluation Metric | Score |
|---|---:|
| MAE | 0.8370 |
| MSE | 1.2360 |
| RMSE | 1.1118 |
| R² Score | 0.3352 |

**Interpretation:**

- The model has an average absolute prediction error of approximately 0.84 rating points.
- The RMSE is approximately 1.11 rating points.
- The R² score indicates that the model explains approximately 33.52% of the variation in movie ratings in the test dataset.

These results represent evaluation performance on the held-out test dataset, not a guarantee of individual prediction accuracy.

## 💻 Streamlit Web Application

CinePred provides an interactive dashboard where users can enter:

**Basic Information**
- Movie name (optional)
- Release year
- Duration
- Genre
- Number of votes

**Cast and Crew**
- Director
- Actor 1
- Actor 2
- Actor 3

After submitting the information, the application displays the predicted movie rating along with a visual rating indicator and movie summary.

## ⚙️ Installation and Setup

Follow these steps to run CinePred locally.

### 1. Clone the Repository

```bash
git clone https://github.com/tabhay2ks-ui/Movie-Rating-Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd Movie-Rating-Prediction
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
python -m streamlit run app.py
```

The application will be available at:

`http://localhost:8501`

## ☁️ Deployment

The application can be deployed using Streamlit Community Cloud.

1. Push the project to GitHub.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub account.
4. Select the Movie-Rating-Prediction repository.
5. Set the main application file to `app.py`.
6. Select Python 3.12.
7. Deploy the application.

## ⚠️ Limitations

- Predicted ratings are estimates, not official IMDb ratings.
- Model performance depends on the quality and coverage of the training dataset.
- The model may struggle with movies having unusual rating patterns.
- Vote count is an input feature, so this application is not designed for predicting ratings before a movie receives votes.
- The R² score indicates there is room for further model improvement.

## 🔮 Future Improvements

- Experiment with advanced regression algorithms.
- Improve feature engineering and model performance.
- Explore additional movie-related features.
- Add movie recommendation functionality.
- Enhance dashboard visualizations.
- Improve the prediction experience and user interface.

## 👨‍💻 Author

**Abhay Tiwari**

Machine Learning Project

GitHub: [tabhay2ks-ui](https://github.com/tabhay2ks-ui)

## 📄 License

Add the project's license information here once a LICENSE file has been included in the repository.