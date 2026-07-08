import nltk
import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
import string
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from heapq import nlargest

# Download required NLTK data
nltk.download('punkt')
nltk.download('stopwords')

# Read the text file
with open("sample.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Print Original Text
print("\n================ ORIGINAL TEXT ================\n")
print(text)

# Tokenize into sentences and words
sentences = sent_tokenize(text)
words = word_tokenize(text.lower())

# Remove stopwords and punctuation
stop_words = set(stopwords.words("english"))

filtered_words = []

for word in words:
    if word not in stop_words and word not in string.punctuation:
        filtered_words.append(word)

# Calculate word frequencies
word_frequency = {}

for word in filtered_words:
    if word in word_frequency:
        word_frequency[word] += 1
    else:
        word_frequency[word] = 1

# Score each sentence
sentence_scores = {}

for sentence in sentences:
    sentence_words = word_tokenize(sentence.lower())

    for word in sentence_words:
        if word in word_frequency:
            if sentence not in sentence_scores:
                sentence_scores[sentence] = word_frequency[word]
            else:
                sentence_scores[sentence] += word_frequency[word]

# Select top 30% sentences
summary_length = max(1, int(len(sentences) * 0.3))

summary = nlargest(summary_length, sentence_scores, key=sentence_scores.get)

# Join summary sentences
final_summary = " ".join(summary)

# Print Summary
print("\n================ SUMMARY ================\n")
print(final_summary)

print("\n=========================================")
print("Original Sentences :", len(sentences))
print("Summary Sentences  :", len(summary))
