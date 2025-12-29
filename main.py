import streamlit as st
import pandas as pd
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

st.set_page_config(page_title="Word Cloud Generator", layout="wide")



# -----------------------------
# Load Google Sheet
# -----------------------------
sheet_url = "https://docs.google.com/spreadsheets/d/e/2PACX-1vQt3g4nkoAbkJD-KBBp7R9RbdCmGtHiy6BjYuH6_96x6_BiswwxAGJllEJzTraSPWmaSxQDRXcnqhGB/pub?gid=1046406617&single=true&output=csv"

st.subheader("Loaded Google Sheet")
st.write(sheet_url)

df = pd.read_csv(sheet_url)

if 'Words' not in df.columns:
    st.error("The Google Sheet does not contain a 'Words' column.")
    st.stop()

# -----------------------------
# Process Words
# -----------------------------
word_list = [
    w.strip().lower()
    for entry in df['Words'].dropna()
    for w in entry.split(':')
    if w.strip()
]

text = ' '.join(word_list)

# -----------------------------
# Generate Word Cloud
# -----------------------------
custom_stopwords = set(STOPWORDS)
custom_stopwords.update({'and', 'the'})

wordcloud = WordCloud(
    width=800,
    height=400,
    background_color='white',
    stopwords=custom_stopwords,
    max_words=200,
    colormap='viridis'
).generate(text)

# -----------------------------
# Display Word Cloud
# -----------------------------
st.subheader("Generated Word Cloud")

fig, ax = plt.subplots(figsize=(12, 6))
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis('off')

st.pyplot(fig)
