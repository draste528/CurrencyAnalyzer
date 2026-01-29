import pandas as pd
import numpy as np

class CurrencyAnalyzer:
    """
    Performs statistical analysis on currency data.
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def get_summary(self):
        """
        Calculates mean, min, max, and percentage change.
        """
        results = []
        currencies = self.df['Currency'].unique()

        for currency in currencies:
            # Filter data for specific currency
            cur_data = self.df[self.df['Currency'] == currency].sort_values('Date')
            
            if cur_data.empty:
                continue

            rates = cur_data['Rate'].values
            
            # Calculations using numpy
            mean_rate = np.mean(rates)
            min_rate = np.min(rates)
            max_rate = np.max(rates)
            
            # Calculate change: (Last - First) / First * 100
            start_rate = rates[0]
            end_rate = rates[-1]
            change_pct = ((end_rate - start_rate) / start_rate) * 100

            results.append({
                'Currency': currency,
                'Mean Rate': round(mean_rate, 4),
                'Min Rate': min_rate,
                'Max Rate': max_rate,
                'Change (%)': round(change_pct, 2)
            })

        return pd.DataFrame(results)

    def find_most_stable_currency(self, summary_df):
        """
        Identifies the currency with the absolute lowest percentage change.
        """
        # Create a copy to avoid SettingWithCopy warning logic if needed, 
        # using absolute value of change to find stability (closest to 0 change)
        summary_df['Abs Change'] = summary_df['Change (%)'].abs()
        most_stable = summary_df.loc[summary_df['Abs Change'].idxmin()]
        return most_stable