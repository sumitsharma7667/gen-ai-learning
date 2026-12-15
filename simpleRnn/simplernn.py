import numpy as np
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences

# 1. IMDB dataset load karo (sirf top 10,000 sabse common words)
vocab_size = 10000
maxlen = 200  # Har review ko 200 tokens ki fixed length mein laayenge

(X_train, y_train), (X_test, y_test) = imdb.load_data(num_words=vocab_size)

# 2. Feature Engineering / Padding: chhote reviews mein 0 add, lambe reviews cut
X_train_pad = pad_sequences(X_train, maxlen=maxlen, padding="pre", truncating="pre")
X_test_pad = pad_sequences(X_test, maxlen=maxlen, padding="pre", truncating="pre")

# 3. Embedding + SimpleRNN architecture
embedding_dim = 32  # Har word ko 32 numbers ke dense vector mein badlega

model = models.Sequential([
    layers.Input(shape=(maxlen,)),
    layers.Embedding(input_dim=vocab_size, output_dim=embedding_dim),
    layers.SimpleRNN(units=32),          # Sequence ko step-by-step padh kar state update karta hai
    layers.Dense(1, activation="sigmoid") # 0 (Negative) se 1 (Positive) ke beech probability
])

model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"],
)

# 4. Model train karo
model.fit(
    X_train_pad,
    y_train,
    epochs=3,
    batch_size=64,
    validation_split=0.2,
)

# Test set par check
test_loss, test_acc = model.evaluate(X_test_pad, y_test, verbose=0)
print(f"Test Accuracy: {test_acc:.4f}")

# IMDB ka word -> integer dictionary lo
word_index = imdb.get_word_index()

# Keras IMDB indexing mein +3 offset hota hai (0=pad, 1=start, 2=unk)
index_from = 3

def encode_review(text: str, vocab_size: int = 10000, maxlen: int = 200):
    words = text.lower().split()
    encoded = []
    for w in words:
        idx = word_index.get(w)
        if idx is not None and (idx + index_from) < vocab_size:
            encoded.append(idx + index_from)
        else:
            encoded.append(2)  # <UNK> unknown word token
    return pad_sequences([encoded], maxlen=maxlen)

reviews = [
    "This movie was amazing, great acting and a gripping story from start to finish.",
    "Boring plot, slow pacing, and a complete waste of time.",
]

X_new = np.vstack([encode_review(r, vocab_size, maxlen) for r in reviews])
probs = model.predict(X_new, verbose=0)

for review, prob in zip(reviews, probs):
    score = float(prob[0])
    sentiment = "Positive" if score >= 0.5 else "Negative"
    print(f"Review: {review}")
    print(f"Probability (Positive): {score:.4f} -> {sentiment}\n")

model.save("simple_rnn_imdb.keras")