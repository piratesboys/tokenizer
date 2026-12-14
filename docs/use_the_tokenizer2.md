# How to Encode and Decode Text

This guide explains how to use the `encode()` and `decode()` functions in the `Tokenizer` class.

## 1. Import the Tokenizer

First, import the `Tokenizer` class from `tokenizer.py`.

```python
from tokenizer import Tokenizer
```

## 2. Create and Train the Tokenizer

Before encoding text, you need to train your tokenizer.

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

## 3. Encode Text

The `encode()` function converts text into a list of token IDs.

```python
text = "Hello world!"

tokens = tokenizer.encode(text)

print(tokens)
```

By default, `encode()` automatically adds two special tokens:

- `<BOS>`: Marks the beginning of the sequence.
- `<EOS>`: Marks the end of the sequence.

You can disable them with `add_special_tokens=False`.

```python
tokens = tokenizer.encode(
    "Hello world!",
    add_special_tokens=False
)
```

## 4. Decode Tokens

The `decode()` function converts token IDs back into text.

```python
decoded_text = tokenizer.decode(tokens)

print(decoded_text)
```

By default, `decode()` ignores special tokens.

You can keep special tokens in the decoded text by setting `skip_special_tokens=False`.

```python
decoded_text = tokenizer.decode(
    tokens,
    skip_special_tokens=False
)
```

## 5. Save and Load Your Tokenizer

You can save your trained tokenizer using `save()`.

```python
tokenizer.save("my_tokenizer.json")
```

Later, you can load it without training it again.

```python
new_tokenizer = Tokenizer()
new_tokenizer.load("my_tokenizer.json")
```

## 6. Complete Example

```python
from tokenizer import Tokenizer

tokenizer = Tokenizer()

texts = [
    "Hello world!",
    "Welcome to my tokenizer."
]

tokenizer.train(texts, vocab_size=1000)

text = "Hello world!"

tokens = tokenizer.encode(text)
decoded = tokenizer.decode(tokens)

print("Original:", text)
print("Tokens:", tokens)
print("Decoded:", decoded)
```

## Conclusion

The `Tokenizer` class provides several useful functions:

| Function | Description |
|---|---|
| `train()` | Trains the tokenizer using BPE. |
| `encode()` | Converts text into token IDs. |
| `decode()` | Converts token IDs back into text. |
| `save()` | Saves the tokenizer to a JSON file. |
| `load()` | Loads a previously trained tokenizer. |

With these functions, you can train, encode, decode, save, and reload your own tokenizer.
