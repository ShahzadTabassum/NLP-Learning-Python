import nltk
nltk.download('punkt')
nltk.download('stopwords')

# from nltk.tokenize import word_tokenize
#
# text = "This product is not good at all"
#
# tokens = word_tokenize(text)
# print(tokens)
#
# from nltk.corpus import stopwords
#
# stop_words = set(stopwords.words('english'))
#
# filtered_words = [word for word in tokens if word.lower() not in stop_words]
#
# print(filtered_words)

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords


def clean_text(text):
    # Tokenize
    tokens = word_tokenize(text)

    # Load stopwords
    stop_words = set(stopwords.words('english'))

    # Remove stopwords
    filtered = [word for word in tokens if word.lower() not in stop_words]

    return filtered


# Test it
text = "I don't like this product, it's really bad"
print(clean_text(text))

import string


def clean_text(text):
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))

    filtered = [
        word for word in tokens
        if word.lower() not in stop_words and word not in string.punctuation
    ]

    return filtered
print(clean_text(text))