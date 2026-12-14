from tokenizer import Tokenizer

tokenizer = Tokenizer()

tokenizer.train(["Hello world!"], vocab_size=300)

tokens = tokenizer.encode("Hello world!")
text = tokenizer.decode(tokens)

print("Decoded text:", text)
