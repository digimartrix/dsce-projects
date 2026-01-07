# Pathfinder AI – Personalized Career Guidance with Groq

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-ff4b4b)
![Groq API](https://img.shields.io/badge/Groq%20API-Fast%20Inference-orange)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🚀 Overview

**Pathfinder AI** is a next-gen Career Strategist powered by **Groq + Llama 3**. It helps users discover high-value career paths based on their interests and skills, delivering personalized, market-aware advice in seconds.

## ✨ Key Features

- **⚡ Ultra-Fast AI Analysis** – Powered by Groq's LPU engine for instant feedback.
- **🎯 Strategic Career Matching** – 3 curated, high-impact career options per query.
- **💎 Dark Ops UI** – A premium, glassmorphism-inspired dark mode interface.
- **💾 Save & Track** – Save interesting career paths for later review.
- **📦 Portable & Easy to Run** – Includes a one-click run script.

## 📌 How It Works

1. Enter your interests (e.g., "I love coding and design").
2. The AI analyzes your profile using Llama 3 via Groq.
3. You get 3 distinct career paths with salary insights and strategic reasoning.
4. Save your favorites or ask follow-up questions.

## ⚡ Quick Start (Recommended)

Run the app instantly with the included script (Mac/Linux):

```sh
sh run.sh
```

This will automatically:
- Create a virtual environment
- Install dependencies
- Launch the app

## 🛠️ Manual Setup

1. **Clone & Enter Directory:**
   ```sh
   git clone <repo-url>
   cd "chatbot for careere guidance"
   ```

2. **Install Dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Set API Key:**
   Create a `.env` file in the root directory:
   ```ini
   GROQ_API_KEY=gsk_your_groq_api_key_here
   ```

4. **Run App:**
   ```sh
   streamlit run careerBot.py
   ```

## 🛠️ Tech Stack

- **Frontend:** Streamlit (Custom CSS)
- **AI Core:** Groq API (Llama 3.3 70B)
- **Language:** Python 3.10+

## ⚠️ Disclaimer

This tool uses the **Groq API**. Ensure you have a valid API key and comply with their usage policies.
