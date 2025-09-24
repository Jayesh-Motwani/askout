import streamlit as st
import time
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Compatibility Predictor ❤️", page_icon="💻", layout="centered")

st.markdown("<h1 style='text-align: center; color: #ff4b4b;'>💻 Compatibility Predictor ❤️</h1>", unsafe_allow_html=True)

st.write("### Training compatibility model between you and me...")

progress_bar = st.progress(0)
status_text = st.empty()

for i in range(1, 101):
    progress_bar.progress(i)
    status_text.text(f"Training step {i}/100")
    time.sleep(0.02)

st.success("✅ Model trained successfully!")

st.markdown("### 📉 Loss Curve (Convergence)")
steps = np.arange(1, 101)
loss = np.exp(-steps/20) + np.random.normal(0, 0.02, size=100)

fig1, ax1 = plt.subplots()
ax1.plot(steps, loss, color="#ff4b4b", linewidth=2)
ax1.set_xlabel("Training Steps")
ax1.set_ylabel("Loss")
ax1.set_title("Model Loss Over Time")
st.pyplot(fig1)

st.markdown("### 🔎 Confusion Matrix")
cm = [[95, 5],
      [2, 98]]

fig2, ax2 = plt.subplots()
sns.heatmap(cm, annot=True, fmt="d", cmap="Reds", cbar=False,
            xticklabels=["Not Match", "Match"],
            yticklabels=["Not Match", "Match"],
            ax=ax2)
ax2.set_title("Prediction Results")
st.pyplot(fig2)

st.markdown("### 📊 Classification Report")
report = """
              precision    recall  f1-score   support

Not Match        0.76      0.89      0.99       100
Best Match       1.00      1.00      1.00         1

accuracy                             0.99       101
"""
st.code(report, language="text")

st.markdown("---")
target_name = "Sanjeevani"
name = st.text_input("🔍 Enter your name to test compatibility:")

if name:
    with st.spinner("Running final predictions..."):
        time.sleep(1.5)

    if name.strip().lower() == target_name.lower():
        st.balloons()
        st.markdown(
            f"<h2 style='text-align: center; color: #ff4b4b;'>💖 Best Match Found 💖</h2>"
            f"<h3 style='text-align: center;'>Will you go out with me, {name}? 🌹</h3>",
            unsafe_allow_html=True
        )
    else:
        st.error("❌ Prediction: No strong match found. Try again?")
