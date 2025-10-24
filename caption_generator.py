import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Expanded list of genres
GENRES = [
    "romantic", 
    "funny", 
    "travel", 
    "motivational", 
    "aesthetic", 
    "attitude", 
    "nature", 
    "party", 
    "sad", 
    "friendship"
]

def generate_captions(description, mood):
    captions = {}
    for genre in GENRES:
        prompt = f"Write exactly 5 unique Instagram-style captions in a {genre} tone for this description: '{description}'. Mood: {mood}. Number them 1 to 5."
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=250
        )
        # Clean output: split by lines and remove numbering if needed
        lines = [line.strip("0123456789. ") for line in response.choices[0].message.content.strip().split("\n") if line.strip()]
        captions[genre] = lines[:5]

    # Summary
    summary_prompt = f"Write a short summary (2 sentences) for this picture: {description}. Mood: {mood}."
    summary = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": summary_prompt}],
        max_tokens=100
    ).choices[0].message.content.strip()

    # Story
    story_prompt = f"Write a short creative story (5-6 sentences) inspired by this picture: {description}. Mood: {mood}."
    story = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": story_prompt}],
        max_tokens=200
    ).choices[0].message.content.strip()

    return {"captions": captions, "summary": summary, "story": story}
