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
    @keyframes move-stars {
        from {
            background-position: 0 0;
        }
        to {
            background-position: -10000px 5000px;
        }
    }

    @keyframes glow {
        0%, 100% {
            text-shadow: 0 0 3px #ff4b4b, 0 0 5px #ff4b4b;
        }
        50% {
            text-shadow: 0 0 5px #ff4b4b, 0 0 10px #ff4b4b;
        }
    }

    @keyframes float {
        0%, 100% {
            transform: translateY(0px);
        }
        50% {
            transform: translateY(-10px);
        }
    }

    @keyframes pulse {
        0%, 100% {
            opacity: 0.6;
        }
        50% {
            opacity: 1;
        }
    }

    .stApp {
        background-color: #000000;
        background-image:
            radial-gradient(white, rgba(255, 255, 255, 0.08) 1.5px, transparent 30px),
            radial-gradient(white, rgba(255, 255, 255, 0.05) 1px, transparent 20px),
            radial-gradient(gold, rgba(255, 215, 0, 0.08) 1.5px, transparent 30px),
            radial-gradient(gold, rgba(255, 215, 0, 0.04) 1.5px, transparent 30px),
            radial-gradient(#ff4b4b, rgba(255, 75, 75, 0.03) 2px, transparent 40px);
        background-size: 550px 550px, 350px 350px, 250px 250px, 150px 150px, 400px 400px;
        background-position: 0 0, 40px 60px, 130px 270px, 70px 100px, 200px 150px;
        background-attachment: fixed;
        animation: move-stars 200s linear infinite;
    }

    .st-emotion-cache-1y4p8pa {
        background-color: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 75, 75, 0.15);
        backdrop-filter: blur(1.5px);
    }

    .floating-heart {
        position: fixed;
        color: #ff4b4b;
        font-size: 20px;
        animation: float 3s ease-in-out infinite, pulse 2s ease-in-out infinite;
        pointer-events: none;
        z-index: 1000;
    }

    .heart-1 { top: 20%; left: 10%; animation-delay: 0s; }
    .heart-2 { top: 60%; right: 15%; animation-delay: 1s; }
    .heart-3 { bottom: 30%; left: 20%; animation-delay: 2s; }
    .heart-4 { top: 40%; right: 25%; animation-delay: 1.5s; }

    .enhanced-card {
        background: linear-gradient(135deg, rgba(255, 75, 75, 0.1), rgba(255, 255, 255, 0.05));
        border: 1px solid rgba(255, 75, 75, 0.2);
        border-radius: 15px;
        padding: 20px;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px rgba(255, 75, 75, 0.1);
        margin: 10px 0;
    }

    .metric-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 75, 75, 0.3);
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        backdrop-filter: blur(5px);
    }
    </style>

    <div class="floating-heart heart-1">💖</div>
    <div class="floating-heart heart-2">✨</div>
    <div class="floating-heart heart-3">💫</div>
    <div class="floating-heart heart-4">🌟</div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    "<h1 style='text-align: center; color: #ff4b4b; animation: glow 4s infinite ease-in-out;'>Compatibility Predictor "
    "❤️</h1>",
    unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #f0f2f6;'>An advanced AI model to determine our romantic fate. 🌹</p>",
            unsafe_allow_html=True)

st.markdown("""
<div class="enhanced-card">
    <h3 style='color: #ff4b4b; text-align: center;'>🔬 Advanced Neural Network Analysis</h3>
    <p style='color: #f0f2f6; text-align: center;'>Using cutting-edge algorithms to study cosmic patterns (It's written in the stars)</p>
</div>
""", unsafe_allow_html=True)

st.divider()

st.write("### ⏳ Training Compatibility Model...")
st.caption("Please wait while the model learns the complex patterns of compatibility between you and me.")

progress_bar = st.progress(0, text="Initializing training...")
status_text = st.empty()

col1, col2, col3 = st.columns(3)
with col1:
    accuracy_metric = st.empty()
with col2:
    loss_metric = st.empty()
with col3:
    epoch_metric = st.empty()

for i in range(1, 101):
    status_text.text(f"Training on data point {i}/100...")
    progress_bar.progress(i, text=f"Training Progress: {i}%")

    current_accuracy = min(0.97, 0.5 + (i / 100) * 0.47)
    current_loss = max(0.03, 0.8 - (i / 100) * 0.77)

    accuracy_metric.markdown(f"""
    <div class="metric-card">
        <h4 style='color: #ff4b4b; margin: 0;'>Accuracy</h4>
        <h2 style='color: #f0f2f6; margin: 5px 0;'>{current_accuracy:.3f}</h2>
    </div>
    """, unsafe_allow_html=True)

    loss_metric.markdown(f"""
    <div class="metric-card">
        <h4 style='color: #ff4b4b; margin: 0;'>Loss</h4>
        <h2 style='color: #f0f2f6; margin: 5px 0;'>{current_loss:.3f}</h2>
    </div>
    """, unsafe_allow_html=True)

    epoch_metric.markdown(f"""
    <div class="metric-card">
        <h4 style='color: #ff4b4b; margin: 0;'>Epoch</h4>
        <h2 style='color: #f0f2f6; margin: 5px 0;'>{i}/100</h2>
    </div>
    """, unsafe_allow_html=True)

    time.sleep(0.02)

progress_bar.progress(100, text="Training Complete!")
st.success("✅ Model trained successfully!")

st.divider()

st.markdown("### 📊 Model Performance Metrics")

col1, col2 = st.columns(2)

plt.style.use("dark_background")
plt.rcParams.update({
    "figure.facecolor": "none",
    "axes.facecolor": "none",
    "axes.labelcolor": "white",
    "xtick.color": "white",
    "ytick.color": "white",
    "text.color": "white",
    "axes.edgecolor": (1.0, 1.0, 1.0, 0.5)
})

with col1:
    st.markdown("#### 📉 Loss Curve")
    steps = np.arange(1, 101)
    loss = 0.5 * np.exp(-steps / 20) + np.random.normal(0, 0.015, size=100)
    loss[0] = 0.8

    fig1, ax1 = plt.subplots()
    ax1.plot(steps, loss, color="#ff4b4b", linewidth=2.5, alpha=0.8)
    ax1.set_xlabel("Training Steps")
    ax1.set_ylabel("Loss")
    ax1.set_title("Model Convergence")
    ax1.grid(True, linestyle='--', alpha=0.3)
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

st.markdown("#### 🎯 Model Performance Dashboard")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="metric-card">
        <h4 style='color: #ff4b4b;'>Precision</h4>
        <h2 style='color: #f0f2f6;'>0.95</h2>
        <p style='color: #888; font-size: 12px;'>High precision rate</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <h4 style='color: #ff4b4b;'>Recall</h4>
        <h2 style='color: #f0f2f6;'>0.98</h2>
        <p style='color: #888; font-size: 12px;'>Excellent recall</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <h4 style='color: #ff4b4b;'>F1-Score</h4>
        <h2 style='color: #f0f2f6;'>0.97</h2>
        <p style='color: #888; font-size: 12px;'>Good performance</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="metric-card">
        <h4 style='color: #ff4b4b;'>Accuracy</h4>
        <h2 style='color: #f0f2f6;'>97.0%</h2>
        <p style='color: #888; font-size: 12px;'>Overall accuracy</p>
    </div>
    """, unsafe_allow_html=True)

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
            <div class="enhanced-card" style='text-align: center; border: 2px solid #ff4b4b;'>
                <h2 style='color: #ff4b4b;'>💖 Best Match Found 💖</h2>
                <h3>LOOK AT THAT, {name.title()}!</h3>
                <p>Model ne toh boldiya. Now there's only one question left 👀</p>
                <h3 style='font-weight: bold; color: #ff4b4b;'>Will you go out with me? 🌹</h3>
                <div style='margin-top: 20px;'>
                    <span style='font-size: 24px;'>💕 ✨ 💫 🌟 💖</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("""
        <script>
        setTimeout(function() {
            const hearts = ['💖', '💕', '💗', '💓', '💝'];
            for(let i = 0; i < 10; i++) {
                setTimeout(() => {
                    const heart = document.createElement('div');
                    heart.innerHTML = hearts[Math.floor(Math.random() * hearts.length)];
                    heart.style.position = 'fixed';
                    heart.style.left = Math.random() * 100 + '%';
                    heart.style.top = '100%';
                    heart.style.fontSize = '30px';
                    heart.style.zIndex = '9999';
                    heart.style.pointerEvents = 'none';
                    heart.style.animation = 'float 3s ease-out forwards';
                    document.body.appendChild(heart);
                    setTimeout(() => heart.remove(), 3000);
                }, i * 200);
            }
        }, 1000);
        </script>
        """, unsafe_allow_html=True)

    else:
        st.toast('Hmm, not a match.', icon='😔')
        st.error("Prediction: Not a strong match.", icon="💔")
        st.info("The model suggests we are not compatible! Feel free to try another name.")

        st.markdown("""
        <div class="enhanced-card" style='text-align: center;'>
            <p style='color: #f0f2f6;'>Don't worry! The model is still learning... 🤖</p>
            <p style='color: #888;'>Hint: The name starts with S and ends in an I 😉</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 20px;'>
    <p style='color: #888; font-size: 14px;'>
        I Put a Lot of Effort Into This 😞
    </p>
    <div style='margin-top: 10px;'>
        <span style='font-size: 20px; margin: 0 10px;'>🌟</span>
        <span style='font-size: 20px; margin: 0 10px;'>💫</span>
        <span style='font-size: 20px; margin: 0 10px;'>✨</span>
        <span style='font-size: 20px; margin: 0 10px;'>💖</span>
        <span style='font-size: 20px; margin: 0 10px;'>🌟</span>
    </div>
</div>
""", unsafe_allow_html=True)
