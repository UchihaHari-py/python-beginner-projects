#gemini chatbot
import requests
def main(text):
    #enter gemini api key
    API_KEY="GEMINI_API_KEY"
    print("💡Thinking...")
    response=requests.post(
    url="https://generativelanguage.googleapis.com/v1beta/interactions",
    headers={
        'Content-Type': 'application/json',
        'x-goog-api-key': API_KEY
    },
    json={
    #enter gemini model
    "model": "GEMINI_MODEL",
    "input": text
    })
    return response.json()["steps"][1]["content"][0]["text"]
print("🤖 chatbot")
print("Enter stop to exit")
while True:
    text=input("Ask Gemini:").strip()
    if text.lower()=="stop":
        break
    else:
        print(f"user: {text}")
        print(main(text))
