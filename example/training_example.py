import tokenizer

dataset = [
    "Hello world!",
]

tokenizer.train(
    dataset,
    vocab_size=300,
    min_frequency=2
)
