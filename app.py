
import streamlit as st
import pandas as pd
import numpy as np
import joblib

from pathlib import Path


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="CinePred | Movie Rating AI",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #10131C;
    color: #F5F5F7;
}

[data-testid="stSidebar"] {
    background-color: #171B28;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

.hero {
    background: linear-gradient(120deg, #25213D, #171B2C);
    padding: 35px;
    border-radius: 18px;
    border: 1px solid #39334F;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
    color: #FFFFFF;
    margin-bottom: 10px;
}

.hero p {
    color: #B8B8CC;
    font-size: 16px;
}

.section-title {
    font-size: 23px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 15px;
    color: #FFFFFF;
}

div[data-testid="stForm"] {
    background: #171B28;
    border: 1px solid #30364A;
    border-radius: 15px;
    padding: 22px;
}

.result-card {
    background: linear-gradient(135deg, #292443, #1B2030);
    border: 1px solid #65528B;
    border-radius: 18px;
    padding: 30px;
    text-align: center;
    margin-top: 20px;
}

.rating-number {
    color: #D5B8FF;
    font-size: 58px;
    font-weight: 800;
}

.rating-label {
    color: #B8B8CC;
    font-size: 14px;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #7654C8, #A16BDB);
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 45px;
    font-weight: 700;
    width: 100%;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(90deg, #8968DA, #B17BE8);
    color: white;
    border: none;
}

.footer {
    text-align: center;
    color: #85899B;
    padding: 20px 0;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. LOAD TRAINED MODEL
# =====================================================

@st.cache_resource
def load_model():

    model_path = Path(
        "models/movie_rating_prediction_model.pkl"
    )

    if not model_path.exists():
        raise FileNotFoundError(
            f"Model file not found: {model_path}"
        )

    return joblib.load(model_path)


try:

    model = load_model()

except Exception as e:

    st.error(f"Unable to load trained model: {e}")
    st.stop()


# =====================================================
# 4. SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("## 🎬 CinePred")

    st.caption("MOVIE RATING INTELLIGENCE")

    st.divider()

    st.markdown("### Navigation")

    st.markdown("🏠 Movie Predictor")
    st.markdown("📊 Model Performance")
    st.markdown("ℹ️ About Project")

    st.divider()

    st.markdown("### Model Information")

    st.success("Model loaded successfully")

    st.write("**Algorithm:** Random Forest")
    st.write("**Estimators:** 400")
    st.write("**Max Features:** 0.6")
    st.write("**Max Depth:** None")

    st.divider()

    st.caption(
        "Built with Python, Scikit-learn and Streamlit."
    )


# =====================================================
# 5. HERO SECTION
# =====================================================

st.markdown(
    """
    <div class="hero">
        <h1>🎬 CinePred</h1>
        <p>Discover the predicted IMDb rating of your movie using Machine Learning.</p>
    </div>
    """,
    unsafe_allow_html=True
)


# =====================================================
# 6. MODEL PERFORMANCE OVERVIEW
# =====================================================

st.markdown(
    '<div class="section-title">Model Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Algorithm", "Random Forest")

with col2:
    st.metric("MAE", "0.8370")

with col3:
    st.metric("RMSE", "1.1118")

with col4:
    st.metric("R² Score", "0.3352")

st.divider()


# =====================================================
# 7. MOVIE INPUT FORM
# =====================================================

st.markdown(
    '<div class="section-title">🎥 Enter Movie Details</div>',
    unsafe_allow_html=True
)

st.caption(
    "Provide the movie information below to estimate its rating."
)

with st.form("movie_form"):

    movie_title = st.text_input(
        "Movie Name (optional)",
        placeholder="Enter movie title"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Basic Information")

        year = st.number_input(
            "Release Year",
            min_value=1900,
            max_value=2030,
            value=2024,
            step=1
        )

        duration = st.number_input(
            "Duration (minutes)",
            min_value=1,
            max_value=600,
            value=120,
            step=1
        )

        genre = st.text_input(
            "Genre",
            placeholder="Example: Action, Drama"
        )

        votes = st.number_input(
            "Number of Votes",
            min_value=0,
            value=1000,
            step=100
        )

    with col2:

        st.markdown("#### Cast & Crew")

        director = st.text_input(
            "Director",
            placeholder="Enter director name"
        )

        actor_1 = st.text_input(
            "Actor 1",
            placeholder="Enter first actor"
        )

        actor_2 = st.text_input(
            "Actor 2",
            placeholder="Enter second actor"
        )

        actor_3 = st.text_input(
            "Actor 3",
            placeholder="Enter third actor"
        )

    st.markdown("---")

    submitted = st.form_submit_button(
        "✨ Predict Movie Rating",
        width="stretch"
    )


# =====================================================
# 8. PREDICTION
# =====================================================

if submitted:

    required_fields = {
        "Genre": genre,
        "Director": director,
        "Actor 1": actor_1,
        "Actor 2": actor_2,
        "Actor 3": actor_3
    }

    empty_fields = [
        field
        for field, value in required_fields.items()
        if not value.strip()
    ]

    if empty_fields:

        st.warning(
            "Please fill in: " + ", ".join(empty_fields)
        )

    else:

        # Prepare data in the exact training format.
        # Votes must be log-transformed before prediction.

        input_data = pd.DataFrame([{

            "Year": year,

            "Duration": duration,

            "Genre": genre.strip(),

            "Votes": np.log1p(votes),

            "Director": director.strip(),

            "Actor 1": actor_1.strip(),

            "Actor 2": actor_2.strip(),

            "Actor 3": actor_3.strip()

        }])

        try:

            prediction = float(
                model.predict(input_data)[0]
            )

            # Clip only for display.
            # Keep the original prediction unchanged.

            display_prediction = np.clip(
                prediction, 0, 10
            )

            st.divider()

            st.markdown(
                '<div class="section-title">⭐ Prediction Results</div>',
                unsafe_allow_html=True
            )

            # Prediction result card

            st.markdown(
    f"""
    <div class="result-card">
        <h2>🎬 Predicted Movie Rating</h2>
        <h1>{display_prediction:.2f} / 10</h1>
        <p>Estimated IMDb Rating</p>
    </div>
    """,
    unsafe_allow_html=True
)

            st.progress(
                float(display_prediction / 10)
            )

            st.success(
                "Movie rating prediction completed successfully!"
            )

            # Movie summary

            st.markdown("### 🎞️ Movie Summary")

            r1, r2, r3 = st.columns(3)

            with r1:
                st.metric("Release Year", str(year))

            with r2:
                st.metric("Duration", f"{duration} min")

            with r3:
                st.metric("Votes", f"{votes:,}")

            st.write(
                f"**Movie:** {movie_title.strip() or 'Not provided'}"
            )

            st.write(f"**Genre:** {genre.strip()}")

            st.write(f"**Director:** {director.strip()}")

            st.write(
                f"**Cast:** {actor_1}, {actor_2}, {actor_3}"
            )

            # Explanation

            with st.expander("ℹ️ About this prediction"):

                st.write(
                    "This prediction is generated using a "
                    "tuned Random Forest regression model."
                )

                st.write(
                    "Test MAE: 0.8370 rating points."
                )

                st.write(
                    "The MAE is an average error across the "
                    "test set, not a confidence interval for "
                    "this individual prediction."
                )

                st.write(
                    "The predicted rating is an estimate, "
                    "not an official IMDb rating."
                )

        except Exception as e:

            st.error(
                f"Prediction failed: {e}"
            )


# =====================================================
# 9. MODEL INFORMATION
# =====================================================

st.divider()

with st.expander("📊 About the Machine Learning Model"):

    st.write("""
    CinePred uses a tuned Random Forest Regressor trained
    on the IMDb Movies India dataset.

    The model uses the following features:

    - Release Year
    - Movie Duration
    - Genre
    - Number of Votes
    - Director
    - Actor 1
    - Actor 2
    - Actor 3

    Preprocessing includes numerical imputation, scaling,
    categorical imputation and One-Hot Encoding.
    """)

    performance = pd.DataFrame({

        "Metric": [
            "MAE",
            "MSE",
            "RMSE",
            "R² Score"
        ],

        "Value": [
            0.8370,
            1.2360,
            1.1118,
            0.3352
        ]

    })

    st.dataframe(
        performance,
        width="stretch",
        hide_index=True
    )


# =====================================================
# 10. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        <p>🎬 CinePred — Movie Rating Prediction</p>
        <p>Built using Python | Scikit-learn | Random Forest | Streamlit</p>
        <p>Machine Learning Project</p>
    </div>
    """,
    unsafe_allow_html=True
)
