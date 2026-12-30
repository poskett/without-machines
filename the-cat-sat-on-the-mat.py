# Declaration: Code generated using Anthropic Claude (Sonnet 5.6)
import re
import ollama

text = "The cat sat on the mat."

tokens = re.findall(r"\w+|[^\w\s]", text)

print("| Token | ASCII | Vector (first 4 numbers) | Binary |")
print("|---|---|---|---|")

for token in tokens:
    ascii_codes = " ".join(str(ord(c)) for c in token)
    binary = " ".join(format(ord(c), "08b") for c in token)

    embedding = ollama.embed(model="nomic-embed-text", input=token)["embeddings"][0]
    vector = ", ".join(f"{x:.3f}" for x in embedding[:4])

    print(f"| {token} | {ascii_codes} | [{vector}, …] | {binary} |")

ascii_line = " ".join(str(ord(c)) for c in text)
binary_line = " ".join(format(ord(c), "08b") for c in text)

embedding = ollama.embed(model="nomic-embed-text", input=text)["embeddings"][0]
embedding_line = ", ".join(f"{x:.3f}" for x in embedding[:26])

print()
print(f"ASCII: {ascii_line}")
print()
print(f"Embedding: [{embedding_line}, …]")
print()
print(f"Binary: {binary_line}")
