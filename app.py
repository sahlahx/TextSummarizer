
import streamlit as st
import re
from collections import Counter

# Common English words
stop_words = {
    "a", "an", "the", "is", "are", "was", "were",
    "and", "or", "but", "in", "on", "at", "to",
    "of", "for", "with", "it", "this", "that",
    "as", "by", "from", "be", "been", "being",
    "has", "have", "had", "do", "does", "did",
    "will", "would", "can", "could", "should",
    "i", "you", "he", "she", "we", "they",
    "my", "your", "his", "her", "our", "their"
}

# Split text into sentences
def split_sentences(text):
    return [
        s.strip() for s in re.split(r'(?<=[.!?])\s+', text.strip())
        if s.strip()
    ]

# Generate summary
def generate_summary(text, num_sentences):

    sentences = split_sentences(text)

    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    filtered_words = [
        word for word in words
        if word not in stop_words
    ]

    word_frequencies = Counter(filtered_words)

    sentence_scores = {}

    for sentence in sentences:

        sentence_words = re.findall(
            r'\b[a-zA-Z]+\b', sentence.lower()
        )

        sentence_words = [
            word for word in sentence_words
            if word not in stop_words
        ]

        if sentence_words:

            score = sum(
                word_frequencies[word]
                for word in sentence_words
            ) / len(sentence_words)

            sentence_scores[sentence] = score

    important_sentences = sorted(
        sentence_scores,
        key=sentence_scores.get,
        reverse=True
    )[:num_sentences]

    summary = [
        sentence for sentence in sentences
        if sentence in important_sentences
    ]

    return " ".join(summary)


# Website design
st.set_page_config(
    page_title="Text Summarizer",
    page_icon="📝",
    layout="centered"
)

st.title("📝 Automatic Text Summarizer")

st.write(
    "Enter a lengthy paragraph or article "
    "and generate a shorter summary using NLP."
)

st.divider()

# Text input
article = st.text_area(
    "Enter your text here:",
    height=250,
    placeholder="Paste your article or paragraph here..."
)

# Summary length
num_sentences = st.slider(
    "Choose summary length (sentences):",
    min_value=1,
    max_value=10,
    value=3
)

# Summarize button
if st.button("✨ Generate Summary", use_container_width=True):

    if not article.strip():

        st.warning("Please enter some text first.")

    else:

        sentences = split_sentences(article)

        if len(sentences) < 2:

            st.warning(
                "Please enter an article with at least two sentences."
            )

        else:

            summary = generate_summary(
                article,
                min(num_sentences, len(sentences))
            )

            original_words = len(article.split())
            summary_words = len(summary.split())

            compression = (
                (1 - summary_words / original_words) * 100
            )

            st.success("Summary generated successfully!")

            st.subheader("📄 Your Summary")

            st.write(summary)

            st.divider()

            st.subheader("📊 Text Statistics")

            col1, col2, col3 = st.columns(3)

            col1.metric("Original Words", original_words)

            col2.metric("Summary Words", summary_words)

            col3.metric(
                "Reduction",
                f"{compression:.1f}%"
            )

st.caption(
    "NLP Semester Project | Automatic Text Summarization System"
)
