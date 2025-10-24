# 📸 AI Caption & Song Suggester

This project is an end-to-end **AI Caption & Song Generator** built using the **Groq API** and free music APIs.  
It allows users to upload or describe an image and instantly generate **captions, summaries, creative stories**, and **song recommendations** that match the mood and vibe of the image.

The repository contains everything needed to run the app locally or deploy it on Streamlit/Vercel.

---

## ✨ Features

- 🧠 **AI-Generated Captions** – Converts visual or text input into multiple creative captions.  
- 🎭 **Genre Variety** – Romantic, Funny, Travel, Motivational, Aesthetic, Nature, and more.  
- ✍️ **Story & Summary Generation** – Transforms your photo or description into a narrative.  
- 🎵 **Song Recommendations** – Suggests free songs matching the mood using the Deezer API.  
- 🌈 **Interactive UI** – Gradient-styled results with expanders and animations.  
- ⚡ **Completely Free** – Uses Groq’s free LLM and open APIs only.

---

## 🧰 Requirements

- Python 3.9 or higher  
- Valid **Groq API Key** (get one free from [Groq Console](https://console.groq.com))  
- Internet connection for API calls  
- Required Python packages listed in `requirements.txt`

---

## 🧩 Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/tanishkraghav/ai-caption-song-suggester.git
cd ai-caption-song-suggester

```bash

2️⃣ Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Add your Groq API key

Create a .env file in the project root and add:

GROQ_API_KEY="your_groq_api_key_here"

🚀 Running the App
streamlit run app.py
