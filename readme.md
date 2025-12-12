 Programming Assignment 1
Basic Text Preprocessing and Tokenization

Student: Thanachai Naksomboon

 Overview

This project preprocesses and analyzes text data from the file alice29.txt using Python.
It includes cleaning text, tokenization, word frequency analysis, and performance comparison between three NLP frameworks:

NLTK

TextBlob

spaCy

 Input

alice29.txt (provided locally)

 Output Files
File	Description
cleaned.txt	Cleaned text (no stopwords, no emoticons, normalized whitespace)
words.txt	List of tokenized sentences and words
top10words.txt	Top 10 most frequent words with counts
time_compares.txt	Speed comparison of NLTK, TextBlob, spaCy
🛠 Features Implemented
✔ Text Cleaning

Lowercasing

Remove punctuation

Remove emojis/emoticons

Remove extra whitespace

Remove stopwords

Preserve natural paragraph line breaks

✔ Tokenization

Sentence tokenization (NLTK)

Word tokenization (NLTK)

✔ Frequency Analysis

Count word frequencies

Select top 10 most frequent words

Save results to file

✔ Framework Speed Comparison

Measured sentence tokenization speed using time.time():

Framework	Time (seconds)
NLTK	0.152132
TextBlob	0.239437
spaCy	5.935786

✔ NLTK is the fastest
✔ spaCy is the slowest because it loads a full linguistic model