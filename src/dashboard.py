
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer
from wordcloud import WordCloud
import nltk
nltk.download('vader_lexicon')

st.set_page_config(page_title="Revolut GTM Intelligence", layout="wide")

data=pd.read_csv(
    "Data/output/Revolut_classified.csv",
    encoding='cp1252',#window encoding
    on_bad_lines='skip')
sia = SentimentIntensityAnalyzer()
data["Sentiment"] = data["Summary"].apply(lambda x: sia.polarity_scores(str(x))["compound"])

st.title("Revolut GTM Intelligence Dashboard")
st.markdown("**15 public signals → categorized, timed, sentiment-scored, keyword-extracted**")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Category Distribution")
    fig, ax = plt.subplots()
    values = data["Category"].value_counts()
    ax.bar(values.index, values.values)
    ax.set_xticklabels(values.index, rotation=45, ha='right')
    st.pyplot(fig)

with col2:
    st.subheader("Quarter Breakdown")
    fig, ax = plt.subplots()
    ax.pie(data["quarter"].value_counts().values,
           labels=data["quarter"].value_counts().index, autopct='%1.1f%%')
    st.pyplot(fig)

st.subheader("Sentiment (VADER)")
fig, ax = plt.subplots()
ax.hist(data["Sentiment"], bins=10, color='#55A868', edgecolor='black')
ax.axvline(data["Sentiment"].mean(), color='red', linestyle='--')
st.pyplot(fig)

st.subheader("Top Keywords (TF-IDF Word Cloud)")
texts = (data["Summary"] + " " + data["Data Point"]).fillna("")
vectorizer = TfidfVectorizer(stop_words='english', max_features=100)
tfidf_matrix = vectorizer.fit_transform(texts)
keywords = dict(zip(vectorizer.get_feature_names_out(), tfidf_matrix.sum(axis=0).A1))
wc = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(keywords)
fig, ax = plt.subplots()
ax.imshow(wc, interpolation='bilinear')
ax.axis('off')
st.pyplot(fig)

st.markdown(open("Data/output/summary.md").read())