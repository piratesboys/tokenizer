from tokenizer import Tokenizer

tokenizer = Tokenizer()

tokenizer.train(["Hello world!"], vocab_size=300)

tokens = tokenizer.encode(
    "Hello world!",
    add_special_tokens=True
)

print("With special tokens:", tokens)

decoded = tokenizer.decode(
    tokens,
    skip_special_tokens=False
)

print("Decoded:", decoded)
