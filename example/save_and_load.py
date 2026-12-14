from tokenizer import Tokenizer

tokenizer = Tokenizer()

tokenizer.train(
    ["Hello world!", "Welcome to Python!"],
    vocab_size=300
)

tokenizer.save("my_tokenizer.json")

new_tokenizer = Tokenizer()
new_tokenizer.load("my_tokenizer.json")

print("Tokenizer loaded!")
print(new_tokenizer.encode("Hello world!"))
