import requests
from bs4 import BeautifulSoup
import pandas as pd
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

url = "http://toscrape.com"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")
clean_text = soup.get_text()

response_2 = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"List the first 5 book titles and their prices found in this webpage text:\n\n{clean_text}"
)

data = [{"Website": url, "Books_Found": response_2.text}]
df = pd.DataFrame(data)
df.to_csv("books_summary.csv", index=False)

print("Success! Open books_summary.csv to see what Gemini extracted.")


