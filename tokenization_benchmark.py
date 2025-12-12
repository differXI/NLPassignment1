import re
import time
from collections import Counter

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize

from textblob import TextBlob
import spacy

# ---------------------------------------------------------
# Setup NLTK
# ---------------------------------------------------------
nltk.download("punkt")
nltk.download("stopwords")
stop_words = set(stopwords.words("english"))

# ---------------------------------------------------------
# 1) LOAD INPUT FILE (keep lines)
# ---------------------------------------------------------
with open("alice29.txt", "r", encoding="utf-8") as f:
    raw_lines = f.readlines()   # keep multi-line structure


# ---------------------------------------------------------
# 2) CLEANING FUNCTION
# ---------------------------------------------------------
def clean_line(line):
    line = line.lower()

    # remove emoticons / non-ASCII
    line = line.encode("ascii", "ignore").decode()

    # replace tabs/newlines with space
    line = line.replace("\t", " ")

    # remove all non alphabet chars
    line = re.sub(r"[^a-z\s]", " ", line)

    # collapse multiple spaces → single space
    line = re.sub(r"\s+", " ", line).strip()

    # remove stopwords
    words = [w for w in line.split() if w not in stop_words]

    return " ".join(words)


# ---------------------------------------------------------
# 3) CLEAN ALL LINES (keep one blank line max)
# ---------------------------------------------------------
cleaned_lines = []
blank_flag = False

for line in raw_lines:
    cleaned = clean_line(line)

    if cleaned == "":
        if not blank_flag:      
            cleaned_lines.append("")
            blank_flag = True
    else:
        cleaned_lines.append(cleaned)
        blank_flag = False


# ---------------------------------------------------------
# SAVE CLEANED TEXT
# ---------------------------------------------------------
with open("cleaned.txt", "w", encoding="utf-8") as f:
    for line in cleaned_lines:
        f.write(line + "\n")  


# ---------------------------------------------------------
# 4) TOKENIZE (sentences & words)
# ---------------------------------------------------------
# use original raw text for sentence tokenization
with open("alice29.txt", "r", encoding="utf-8") as f:
    full_text = f.read()

sentences = sent_tokenize(full_text)

# words come from cleaned lines
all_words = []
for cl in cleaned_lines:
    if cl.strip():
        all_words.extend(word_tokenize(cl))


# ---------------------------------------------------------
# SAVE words + sentences
# ---------------------------------------------------------
with open("words.txt", "w", encoding="utf-8") as f:
    f.write("=== SENTENCES ===\n")
    for s in sentences:
        f.write(s + "\n")

    f.write("\n=== WORDS ===\n")
    for w in all_words:
        f.write(w + "\n")


# ---------------------------------------------------------
# 5) TOP 10 FREQUENCY WORDS
# ---------------------------------------------------------
top10 = Counter(all_words).most_common(10)

with open("top10words.txt", "w", encoding="utf-8") as f:
    for word, count in top10:
        f.write(f"{word}: {count}\n")


# ---------------------------------------------------------
# 6) RUNTIME COMPARISON
# ---------------------------------------------------------
nlp = spacy.load("en_core_web_sm")
times = {}

# NLTK
start = time.time()
_ = word_tokenize(full_text)
times["nltk"] = time.time() - start

# TextBlob
start = time.time()
_ = TextBlob(full_text).words
times["textblob"] = time.time() - start

# spaCy
start = time.time()
_ = nlp(full_text)
times["spacy"] = time.time() - start

# Save table
with open("time_compares.txt", "w", encoding="utf-8") as f:
    f.write("Framework\tTime (seconds)\n")
    f.write("-------------------------------\n")
    for k, v in times.items():
        f.write(f"{k}\t{v:.6f}\n")


print("\nDONE! Requirements completed.")
print("Generated: cleaned.txt, words.txt, top10words.txt, time_compares.txt")
