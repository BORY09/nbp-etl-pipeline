import requests
import pandas as pd
import sqlite3
from datetime import datetime

def fetch_nbp_data(currency='usd', days=366):
    """Extract: Pobieranie danych z API NBP"""
    url = f"http://api.nbp.pl/api/exchangerates/rates/a/{currency}/last/{days}/?format=json"
    try:
        response = requests.get(url)
        response.raise_for_status() # Sprawdza, czy nie ma błędu HTTP
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Błąd podczas pobierania danych: {e}")
        return None

def transform_data(json_data):
    """Transform: Czyszczenie i prosta statystyka w Pandas"""
    if not json_data:
        return None
    
    # Konwersja do DataFrame
    df = pd.DataFrame(json_data['rates'])
    
    # Zmiana nazw i typów danych
    df['effectiveDate'] = pd.to_datetime(df['effectiveDate'])
    df = df.rename(columns={'effectiveDate': 'date', 'mid': 'rate'})
    
    # --- Tu pokazujesz zacięcie analityczne ---
    # Średnia krocząca (7 dni) - wygładzanie trendu
    df['rolling_mean'] = df['rate'].rolling(window=7).mean()
    
    # Zmienność dzienna (procentowa)
    df['daily_return'] = df['rate'].pct_change() * 100
    
    return df

def load_to_sql(df, db_path='data/finance_data.db'):
    """Load: Zapis do bazy danych SQLite"""
    try:
        conn = sqlite3.connect(db_path)
        # zapisujemy dane, jeśli tabela istnieje - nadpisujemy (replace)
        df.to_sql('currency_rates', conn, if_exists='replace', index=False)
        conn.close()
        print(f"Sukces! Dane zapisane w {db_path}")
    except Exception as e:
        print(f"Błąd bazy danych: {e}")

if __name__ == "__main__":
    # Uruchomienie całego procesu
    print("Rozpoczynam proces ETL...")
    raw_data = fetch_nbp_data('usd', 90)
    clean_df = transform_data(raw_data)
    
    if clean_df is not None:
        load_to_sql(clean_df)
        print(clean_df.tail()) # Podejrzenie ostatnich rekordów