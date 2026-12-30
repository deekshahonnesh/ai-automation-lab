import json
import requests
from bs4 import BeautifulSoup
import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

class Book(BaseModel):
    title: str
    price: str

load_dotenv()
client = genai.Client()

url = "https://wikipedia.org"

headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")
clean_text = soup.get_text()

print("1. Website status:", response.status_code)
print("2. Text length grabbed:", len(clean_text))

response_2 = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"Extract the first 5 book titles and their approximate sales figures (put sales in the price field) from this webpage text:\n\n{clean_text[:15000]}",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=list[Book],
    ),
)


print("3. Gemini output:", response_2.text)

books_list = json.loads(response_2.text)
df = pd.DataFrame(books_list)
df.to_csv("books_clean.csv", index=False)

print("4. Rows saved to Excel:", len(df))