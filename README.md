# 🌿 Mulberry Leaf Disease & Quality Prediction System

An AI-based web application for detecting mulberry leaf diseases and predicting leaf quality using deep learning (MobileNetV2). The system enables real-time image upload and provides accurate disease classification with confidence scores.

---

## 🚀 Features

- 📷 Upload mulberry leaf images for analysis  
- 🤖 Disease prediction using CNN (MobileNetV2)  
- 📊 Real-time prediction with confidence score  
- 🌱 Leaf quality assessment (Good / Moderate / Poor)  
- 🧾 Recommendation based on prediction  
- 📈 Interactive dashboard interface  

---

## 🧠 Model Details

- **Model:** MobileNetV2 (Transfer Learning)  
- **Input Size:** 224 × 224  
- **Classes:**
  - Healthy
  - Leaf Rust
  - Leaf Spot  
- **Test Accuracy:** **94.55%**

---

## ⚙️ How It Works

1. User uploads a mulberry leaf image  
2. Image is preprocessed (resize + normalization)  
3. Deep learning model predicts disease class  
4. System displays:
   - Predicted disease  
   - Confidence score  
   - Leaf quality  
   - Recommendation  

---

## 🌱 Quality Prediction Logic

| Disease Type | Quality | Recommendation |
|-------------|--------|---------------|
| Healthy     | Good   | Suitable for silkworm feeding |
| Leaf Spot   | Moderate | Use with caution |
| Leaf Rust   | Poor   | Not recommended |

---

## 🛠️ Tech Stack

- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Python (Flask)  
- **ML Framework:** TensorFlow / Keras  
- **Libraries:** OpenCV, Pillow  

---

## 📊 Dataset

- Mulberry leaf dataset with 3 classes:
  - Healthy  
  - Leaf Rust  
  - Leaf Spot  

- Dataset split:
  - 70% Training  
  - 15% Validation  
  - 15% Testing  

> ⚠️ Dataset is not included due to size limitations.

---

## 📌 Results

- Achieved **94.55% test accuracy**  
- Model performs well on unseen data  

---

## ▶️ How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/roushan-rajGiet/mulberry-leaf-disease-prediction.git
