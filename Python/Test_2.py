import numpy
import os
import ollama

# Simplest possible usage of ollama
response = ollama.chat(model="phi3", messages=[
    {"role": "user", "content": "What is 2+2?"}
])
print(response["message"]["content"])