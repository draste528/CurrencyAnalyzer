import requests
from datetime import datetime, timedelta
import pandas as pd

class CurrencyFetcher:
    """
    Handles fetching currency exchange rates from the NBRB API.
    API Documentation: https://www.nbrb.by/apihelp/exrates
    """

    def __init__(self):
        self.base_url = "https://api.nbrb.by/exrates/rates/dynamics"
        # 431: USD, 451: EUR, 456: RUB (100 units), 462: CNY (10 units)
        self.all_currency_ids = {
            'USD': 431,
            'EUR': 451,
            'RUB': 456,
            'CNY': 462
        }

    def fetch_data(self, days: int, selected_currencies: list):
        """
        Fetches data for the specified number of days and selected currencies.
        
        Args:
            days (int): Number of days to look back (e.g., 7, 30, 90).
            selected_currencies (list): List of currency codes ['USD', 'EUR'].
            
        Returns:
            pd.DataFrame: A DataFrame containing dates and rates.
        """
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)

        start_str = start_date.strftime("%Y-%m-%d")
        end_str = end_date.strftime("%Y-%m-%d")

        all_data = []

        print(f"Fetching data from {start_str} to {end_str} for {selected_currencies}...")

        for symbol in selected_currencies:
            if symbol not in self.all_currency_ids:
                continue
                
            cur_id = self.all_currency_ids[symbol]
            
            try:
                url = f"{self.base_url}/{cur_id}"
                params = {
                    'startDate': start_str,
                    'endDate': end_str
                }
                
                response = requests.get(url, params=params)
                response.raise_for_status()
                
                data = response.json()
                
                for entry in data:
                    all_data.append({
                        'Date': entry['Date'][:10],
                        'Currency': symbol,
                        'Rate': entry['Cur_OfficialRate']
                    })
                    
            except requests.exceptions.RequestException as e:
                print(f"Error fetching data for {symbol}: {e}")

        if not all_data:
            return pd.DataFrame()

        df = pd.DataFrame(all_data)
        df['Date'] = pd.to_datetime(df['Date'])
        return df