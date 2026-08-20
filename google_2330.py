from bs4 import BeautifulSoup
import requests
from pprint import pprint

url = "https://tw.stock.yahoo.com/quote/2330.TW"

params = {
    "q": "2330"
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
}
response = requests.get(url, headers=headers , params=params)
response.raise_for_status() #有異常就終止



soup = BeautifulSoup(response.text, "html.parser")  #  html原始碼透過 html.parser分析

class_a = soup.find("span", class_="Fz(32px) Fw(b) Lh(1) Mend(16px) D(f) Ai(c) C($c-trend-up)")  # class_ 原因因為 python 有 class指令 衝突
print(f'd = {class_a.text}')