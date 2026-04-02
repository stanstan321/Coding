
import ollama
import requests
import subprocess
import time

# Simplest possible usage of ollama
try:
    requests.get("http://localhost:11434")
    print("Ollama is already running!")
except requests.ConnectionError:
    print("Starting Ollama...")
    try:
        subprocess.Popen(["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(2)
        print("Ollama started!")
    except Exception as e:
        print(f"Failed to start Ollama: {e}")
        print("Please start Ollama manually and try again.")
        exit()

print("Chat with phi3! Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "bye":
        print("Goodbye!")
        break
    
    response = ollama.chat(model="phi3", messages=[
        {"role": "user", "content": user_input}
    ])
    
    print("phi3:", response.message.content, "\n")