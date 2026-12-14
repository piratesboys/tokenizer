# How to Save and Load Your Tokenizer

This guide explains how to save a trained tokenizer and load it later without having to train it again.

## 1. Import the Tokenizer

First, import the `Tokenizer` class from `tokenizer.py`.

```python
from tokenizer import Tokenizer
```

## 2. Create and Train Your Tokenizer

Before saving your tokenizer, you need to train it.

```python
tokenizer = Tokenizer()

texts = [
    "Hello world!",
    "Welcome to my tokenizer.",
    "This is a custom BPE tokenizer."
]

tokenizer.train(
    texts,
    vocab_size=1000,
    min_frequency=2
)
```

## 3. Save Your Tokenizer

Use the `save()` function to save your trained tokenizer.

```python
tokenizer.save("my_tokenizer.json")
```

This creates a JSON file containing:

- The vocabulary.
- The BPE merges.
- The next available token ID.
- The tokenizer version.

You can choose your own file name.

```python
tokenizer.save("english_tokenizer.json")
```

## 4. Load Your Tokenizer

You don't need to train your tokenizer every time you want to use it.

Instead, create a new `Tokenizer` object and call `load()`.

```python
new_tokenizer = Tokenizer()

new_tokenizer.load("my_tokenizer.json")
```

Your trained vocabulary and BPE merges are now restored.

## 5. Use the Loaded Tokenizer

After loading, you can encode and decode text normally.

```python
text = "Hello world!"

tokens = new_tokenizer.encode(text)

decoded_text = new_tokenizer.decode(tokens)

print("Original:", text)
print("Tokens:", tokens)
print("Decoded:", decoded_text)
```

## 6. Complete Example

Here is a complete example showing how to train, save, load, encode, and decode.

```python
from tokenizer import Tokenizer

# Create and train
tokenizer = Tokenizer()

texts = [
    "Hello world!",
    "Welcome to my tokenizer."
]

tokenizer.train(texts, vocab_size=1000)

# Save
tokenizer.save("my_tokenizer.json")

# Load
loaded_tokenizer = Tokenizer()
loaded_tokenizer.load("my_tokenizer.json")

# Encode and decode
text = "Hello world!"

tokens = loaded_tokenizer.encode(text)
decoded = loaded_tokenizer.decode(tokens)

print("Original:", text)
print("Tokens:", tokens)
print("Decoded:", decoded)
```

## Conclusion

The `save()` and `load()` functions make your tokenizer reusable.

- `save()` stores your trained tokenizer in a JSON file.
- `load()` restores the tokenizer from that file.

You only need to train your tokenizer once. After saving it, you can load it whenever you need it!
