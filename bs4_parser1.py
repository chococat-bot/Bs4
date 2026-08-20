from bs4 import BeautifulSoup
import requests
from pprint import pprint

url = "https://chococat-bot.github.io/Bs4/apple.html"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
}

response = requests.get(url, headers=headers)
response.raise_for_status()  # Raise an error if the request was unsuccessful
#pprint(response.text)  # Print the raw HTML content for debugging

soup = BeautifulSoup(response.text, "html.parser")

tag_a = soup.a
tag_b = soup.find("a") #不指定條件 只回傳第一個
tag_c = soup.find("a", href="#macbook")

print(f'a = {tag_a.text}')
print(f'b = {tag_b.text}')
print(f'c = {tag_c.text}')

class_a = soup.find("article", class_="product")  # class_ 原因因為 python 有 class指令 衝突
print(f'd = {class_a.text}')
