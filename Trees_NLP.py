import nltk
from nltk.util import ngrams
from collections import Counter

# Training sentences
positive = "trees provide fresh air"
negative = "trees can fall during storms"

# Test sentence
test = "trees provide air"

# Add start and end tokens
sentences = [
    ["<s>"] + positive.split() + ["</s>"],
    ["<s>"] + negative.split() + ["</s>"]
]

# Create vocabulary
vocabulary = set()

for sentence in sentences:
    vocabulary.update(sentence)

V = len(vocabulary)

print("Vocabulary:", vocabulary)
print("Vocabulary Size:", V)


# Function to calculate N-gram probability and perplexity
def calculate_ngram(n):

    ngram_counts = Counter()
    history_counts = Counter()

    # Create counts from training sentences
    for sentence in sentences:

        # N-gram counts
        ngram_counts.update(ngrams(sentence, n))

        # For unigram
        if n == 1:
            history_counts[()] += len(sentence)

        # For bigram/trigram
        else:
            history_counts.update(ngrams(sentence, n - 1))

    # Prepare test sentence
    test_tokens = ["<s>"] + test.split() + ["</s>"]

    test_ngrams = list(ngrams(test_tokens, n))

    print("\n-----------------------------")
    print(n, "- GRAM MODEL")
    print("-----------------------------")

    print("Test N-grams:", test_ngrams)

    sentence_probability = 1

    print("\nProbabilities:")

    for gram in test_ngrams:

        # UNIGRAM
        if n == 1:

            count = ngram_counts[gram]

            total_words = sum(ngram_counts.values())

            probability = (count + 1) / (total_words + V)

            print(
                gram,
                "| Count =", count,
                "| Probability =", round(probability, 4)
            )

        # BIGRAM
        else:

            history = gram[:-1]

            count = ngram_counts[gram]
            history_count = history_counts[history]

            probability = (count + 1) / (history_count + V)

            print(
                gram,
                "| Count =", count,
                "| History Count =", history_count,
                "| Probability =", round(probability, 4)
            )

        sentence_probability *= probability

    # Number of N-grams
    N = len(test_ngrams)

    # Calculate perplexity
    perplexity = sentence_probability ** (-1 / N)

    print("\nSentence Probability =", sentence_probability)
    print("Number of N-grams =", N)
    print("Perplexity =", perplexity)

    return sentence_probability, perplexity


# Calculate 1-gram
p1, pp1 = calculate_ngram(1)

# Calculate 2-gram
p2, pp2 = calculate_ngram(2)



# Final comparison
print("\n================================")
print("FINAL RESULTS")
print("================================")

print("1-Gram Probability :", p1)
print("1-Gram Perplexity  :", pp1)

print("\n2-Gram Probability :", p2)
print("2-Gram Perplexity  :", pp2)