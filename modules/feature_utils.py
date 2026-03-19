import textstat
import numpy as np
import nltk
from nltk import word_tokenize, sent_tokenize, pos_tag
from collections import Counter
from wordfreq import zipf_frequency

nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')


def count_syllables(word):
    vowels = "aeiouy"
    count = 0
    prev = False
    for c in word.lower():
        if c in vowels:
            if not prev:
                count += 1
            prev = True
        else:
            prev = False
    if word.endswith("e"):
        count = max(1, count - 1)
    return max(1, count)


def extract_features(text):
    text = text.lower()

    words = [w for w in word_tokenize(text) if w.isalpha()]
    sentences = sent_tokenize(text)

    num_words = len(words)
    num_sentences = max(1, len(sentences))

    avg_word_length = np.mean([len(w) for w in words]) if num_words else 0

    flesch_reading_ease = textstat.flesch_reading_ease(text)
    gunning_fog = textstat.gunning_fog(text)
    gunning_fog = min(gunning_fog, 20)

    unique_words = len(set(words))
    type_token_ratio = unique_words / num_words if num_words else 0

    syllables = [count_syllables(w) for w in words]
    avg_syllables_per_word = sum(syllables) / num_words if num_words else 0

    complex_words = sum(1 for s in syllables if s > 2)
    percent_complex_words = complex_words / num_words if num_words else 0

    pos_tags = pos_tag(words)
    pos_counts = Counter(tag for _, tag in pos_tags)

    noun_tags = {'NN', 'NNS', 'NNP', 'NNPS'}
    verb_tags = {'VB', 'VBD', 'VBG', 'VBN', 'VBP', 'VBZ'}

    noun_ratio = sum(pos_counts[t] for t in noun_tags) / num_words if num_words else 0
    verb_ratio = sum(pos_counts[t] for t in verb_tags) / num_words if num_words else 0

    zipf_scores = [zipf_frequency(w, 'en') for w in words]
    avg_zipf_frequency = sum(zipf_scores) / num_words if num_words else 0

    sentence_lengths = [
    len([w for w in word_tokenize(s) if w.isalpha()])
    for s in sentences
    ]


    
    avg_sentence_length = (
        np.percentile(sentence_lengths, 75)
        if sentence_lengths else 0
    )

    avg_sentence_length = min(avg_sentence_length, 35)

    sentence_variance = (
    np.var(sentence_lengths)
    if len(sentence_lengths) > 1 else 0
    )


    return {
        "avg_sentence_length": avg_sentence_length,
        "avg_word_length": avg_word_length,
        "flesch_reading_ease": flesch_reading_ease,
        "gunning_fog": gunning_fog,
        "num_words": num_words,
        "num_sentences": num_sentences,
        "type_token_ratio": type_token_ratio,
        "percent_complex_words": percent_complex_words,
        "avg_syllables_per_word": avg_syllables_per_word,
        "noun_ratio": noun_ratio,
        "verb_ratio": verb_ratio,
        "avg_zipf_frequency": avg_zipf_frequency,
        "sentence_variance": sentence_variance
    }
