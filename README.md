# Automatic Text Summarization System

## Project Overview
The Automatic Text Summarization System is a Natural Language Processing (NLP) based web application that converts lengthy text or articles into shorter summaries by identifying and selecting important sentences.

## Objectives
- Reduce lengthy text into concise summaries.
- Identify important words and sentences.
- Demonstrate the use of NLP techniques.
- Provide a simple and user-friendly web interface.

## Technologies Used
- Python
- Streamlit
- Natural Language Processing (NLP)
- Google Colab
- GitHub

## Methodology
This project uses an extractive, frequency-based summarization technique.

1. The input text is divided into sentences.
2. Words are extracted from the text.
3. Common stop words are removed.
4. Word frequencies are calculated.
5. Each sentence receives a score based on its word frequencies.
6. The highest-scoring sentences are selected to generate the summary.

## Features
- Text input area for articles and paragraphs.
- Adjustable summary length.
- Automatic summary generation.
- Original and summarized word counts.
- Text reduction statistics.

## How to Use
1. Open the web application.
2. Paste an article into the text box.
3. Select the desired summary length.
4. Click Generate Summary.
5. View the generated summary and statistics.

## Deployment
The application is deployed using Streamlit Community Cloud and its source code is hosted on GitHub.
