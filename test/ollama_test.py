import ollama

# Pick your local model name here
model_name = "llama3.1"

try:
    response = ollama.chat(
        model=model_name,
        messages=[
            {"role": "user", "content": "Hey, can you confirm you’re running locally?"}
        ],
    )
    print("Ollama model responded successfully!\n")
    print(response["message"]["content"])

except Exception as e:
    print("Something went wrong:")
    print(e)
