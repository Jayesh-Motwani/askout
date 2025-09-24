import streamlit as st
import time
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Compatibility Predictor ❤️",
    page_icon="💖",
    layout="centered"
)

st.markdown(
    """
    <style>
    .stApp {
        background-image: linear-gradient(to top, #ff9a9e 0%, #fecfef 99%, #fecfef 100%);
        background-attachment: fixed;
        background-size: cover;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown("<h1 style='text-align: center; color: #ff4b4b;'>Compatibility Predictor ❤️</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>An advanced AI model to determine our romantic fate. 🌹</p>", unsafe_allow_html=True)

st.divider()

st.write("### ⏳ Training Compatibility Model...")
st.caption("Please wait while the model learns the complex patterns of compatibility between you and me.")

progress_bar = st.progress(0, text="Initializing training...")
status_text = st.empty()

for i in range(1, 101):
    status_text.text(f"Training on data point {i}/100...")
    progress_bar.progress(i, text=f"Training Progress: {i}%")
    time.sleep(0.02)

progress_bar.progress(100, text="Training Complete!")
st.success("✅ Model trained successfully!")

st.divider()

st.markdown("### 📊 Model Performance Metrics")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 📉 Loss Curve")
    steps = np.arange(1, 101)
    loss = 0.5 * np.exp(-steps/20) + np.random.normal(0, 0.015, size=100)
    loss[0] = 0.8

    fig1, ax1 = plt.subplots()
    ax1.plot(steps, loss, color="#ff4b4b", linewidth=2.5, alpha=0.8)
    ax1.set_xlabel("Training Steps")
    ax1.set_ylabel("Loss")
    ax1.set_title("Model Convergence")
    ax1.grid(True, linestyle='--', alpha=0.6)
    st.pyplot(fig1)
    st.caption("The model seems pretty good innit?")


with col2:
    st.markdown("#### 🔎 Confusion Matrix")
    cm = [[95, 5],
          [2, 98]]

    fig2, ax2 = plt.subplots()
    sns.heatmap(cm, annot=True, fmt="d", cmap="Reds", cbar=False,
                xticklabels=["Not Match", "Match"],
                yticklabels=["Not Match", "Match"],
                ax=ax2, annot_kws={"size": 14})
    ax2.set_xlabel("Predicted Label")
    ax2.set_ylabel("True Label")
    ax2.set_title("Prediction Accuracy")
    st.pyplot(fig2)
    st.caption("It's pretty accurate too.")


st.markdown("#### 📝 Classification Report")
report = """
              precision    recall  f1-score   support

   Not Match       0.98      0.95      0.96       100
   Best Match      0.95      0.98      0.97       100

    accuracy                           0.97       200
   macro avg       0.96      0.96      0.96       200
weighted avg       0.97      0.97      0.97       200
"""
st.code(report, language="text")
st.caption("You HAVE to trust this model.")

st.divider()

st.markdown("### 🔮 Final Prediction")
target_name = "Sanjeevani"
name = st.text_input("✨ Enter your name to see the magic:", placeholder="Your name here...")

if name:
    with st.spinner("Analyzing cosmic connection..."):
        time.sleep(2)

    if name.strip().lower() == target_name.lower():
        st.balloons()
        st.toast('A perfect match!', icon='🎉')
        st.success("Prediction: A 100% compatible match has been found!", icon="💖")
        st.markdown(
            f"""
            <div style='text-align: center; border: 2px solid #ff4b4b; border-radius: 10px; padding: 20px;'>
                <h2 style='color: #ff4b4b;'>💖 Best Match Found 💖</h2>
                <h3>LOOK AT THAT, {name.title()}!</h3>
                <p>Model ne toh boldiya. Now there's only one question left 👀</p>
                <h3 style='font-weight: bold;'>Will you go out with me? 🌹</h3>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.toast('Hmm, not a match.', icon='😔')
        st.error("Prediction: Not a strong match.", icon="💔")
        st.info("The model suggests we are not compatible! Feel free to try another name.")

