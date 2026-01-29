import matplotlib.pyplot as plt
import pandas as pd

class CurrencyVisualizer:
    """
    Handles data visualization using Matplotlib.
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def plot_rates(self, days_title):
        """
        Draws a line chart for selected currencies.
        Args:
            days_title (str): Text describing the period (e.g. "Last 30 Days")
        """
        if self.df.empty:
            print("No data to plot.")
            return

        plt.figure(figsize=(10, 6))
        
        currencies = self.df['Currency'].unique()
        
        for currency in currencies:
            data = self.df[self.df['Currency'] == currency].sort_values('Date')
            plt.plot(data['Date'], data['Rate'], marker='o', label=currency)

        plt.title(f'Currency Rates Dynamics ({days_title}) / Base: BYN')
        plt.xlabel('Date')
        plt.ylabel('Rate (BYN)')
        plt.legend()
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        # This opens the separate window
        plt.show()