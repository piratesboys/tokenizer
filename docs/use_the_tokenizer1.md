### How to use this tokenizer

Go to the file by clicking [here](https://github.com/piratesboys/tokenizer/blob/main/src/tokenizer.py)

name the file **tokenizer**.

in your training file, import the tokenizer:

```python
import tokenizer
```

In your AI training file, create a dictionary like this:
```python
dataset = [
   "hello world, I'm an AI"
]
```

And this:

```python
tokenizer.train(
    dataset,
    vocab_size=300,
    min_frequency=2
)
```

Parameters:

dataset: List of training texts.

vocab_size: Maximum vocabulary size.

min_frequency: Minimum frequency required for a merge.
