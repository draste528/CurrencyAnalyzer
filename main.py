import tkinter as tk
from tkinter import ttk, messagebox
from src.data_fetcher import CurrencyFetcher
from src.data_analyzer import CurrencyAnalyzer
from src.visualizer import CurrencyVisualizer

class CurrencyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NBRB Currency Analyzer")
        self.root.geometry("400x350")

        # --- UI Elements ---

        # 1. Title Label
        title_label = tk.Label(root, text="Currency Analyzer (Base: BYN)", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)

        # 2. Time Period Selection (Combobox)
        period_frame = tk.Frame(root)
        period_frame.pack(pady=5)
        
        tk.Label(period_frame, text="Select Period:").pack(side=tk.LEFT, padx=5)
        
        self.period_var = tk.StringVar()
        self.period_combo = ttk.Combobox(period_frame, textvariable=self.period_var, state="readonly")
        self.period_combo['values'] = ("Week (7 days)", "Month (30 days)", "3 Months (90 days)")
        self.period_combo.current(1) # Set default to "Month" (index 1)
        self.period_combo.pack(side=tk.LEFT)

        # 3. Currency Checkboxes
        currencies_frame = tk.LabelFrame(root, text="Select Currencies")
        currencies_frame.pack(pady=10, padx=20, fill="x")

        self.check_vars = {
            'USD': tk.BooleanVar(value=True), # Default Checked
            'EUR': tk.BooleanVar(value=True), # Default Checked
            'RUB': tk.BooleanVar(value=False),
            'CNY': tk.BooleanVar(value=False)
        }

        for curr, var in self.check_vars.items():
            cb = tk.Checkbutton(currencies_frame, text=curr, variable=var)
            cb.pack(anchor='w', padx=10)

        # 4. Analyze Button
        self.analyze_btn = tk.Button(root, text="Analyze", command=self.run_analysis, bg="#4CAF50", fg="white", font=("Arial", 11))
        self.analyze_btn.pack(pady=20, ipadx=20)

        # 5. Status Label (Empty space at bottom)
        self.status_label = tk.Label(root, text="Ready", fg="gray")
        self.status_label.pack(side=tk.BOTTOM, pady=5)

    def run_analysis(self):
        """
        Executed when 'Analyze' button is clicked.
        """
        # 1. Get selected period
        period_str = self.period_var.get()
        days_map = {
            "Week (7 days)": 7,
            "Month (30 days)": 30,
            "3 Months (90 days)": 90
        }
        days = days_map.get(period_str, 30)

        # 2. Get selected currencies
        selected = [curr for curr, var in self.check_vars.items() if var.get()]

        # Validation: Check if at least one is selected
        if not selected:
            messagebox.showerror("Error", "Please select at least one currency!")
            return

        self.status_label.config(text="Fetching data... Please wait.")
        self.root.update() # Force UI update

        try:
            # 3. Fetch Data
            fetcher = CurrencyFetcher()
            df = fetcher.fetch_data(days, selected)

            if df.empty:
                messagebox.showwarning("Warning", "No data received. Check internet connection.")
                self.status_label.config(text="No data.")
                return

            # 4. Analyze (Print to console for now, or we could add a text box later)
            analyzer = CurrencyAnalyzer(df)
            summary = analyzer.get_summary()
            print("\n--- Analysis Results ---")
            print(summary.to_string(index=False))
            
            stable = analyzer.find_most_stable_currency(summary)
            print(f"Most stable: {stable['Currency']}")

            # 5. Visualize (Opens separate window)
            self.status_label.config(text="Displaying graph...")
            visualizer = CurrencyVisualizer(df)
            visualizer.plot_rates(period_str)
            
            self.status_label.config(text="Done.")

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{e}")
            self.status_label.config(text="Error occurred.")

if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyApp(root)
    root.mainloop()