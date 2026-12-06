
import ollama

response = ollama.chat(
    model="llama3.1:latest",
    messages=[
        {
            "role": "user",
            "content": "Explain Artificial Intelligence in simple English"
        }
    ]
)

print(response["message"]["content"])