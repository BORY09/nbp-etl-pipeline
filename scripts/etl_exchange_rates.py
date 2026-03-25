import requests
import pandas as pd

# Pobieramy kurs dolara z ostatnich 30 dni
url = "http://api.nbp.pl/api/exchangerates/rates/a/usd/last/30/?format=json"
response = requests.get(url)
data = response.json()

# Tworzymy DataFrame
df = pd.DataFrame(data['rates'])
print(df.head())''