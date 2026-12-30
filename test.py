from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

filename = filename = "example.py" #or file  path


with open(filename, "r") as f:
    k = f.read()

prompt = f"Review the following code and tell me if it is correct or if there are any errors:\n\n{k}"

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)

print(response.text)

