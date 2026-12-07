import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


class DataAnalyzer:


    def __init__(self):
        self.output_folder = Path("reports/charts")
        self.output_folder.mkdir(
            parents=True, exist_ok=True
        )


    def analyze(self, customers, sales, tickets):


        # Chart 1: Customer City Distribution
        customers["city"].value_counts().plot(
            kind="bar",
            title="Customer Distribution by City"
        )
        plt.xlabel("City")
        plt.ylabel("Number of Customers")
        plt.tight_layout()
        plt.savefig(self.output_folder / "01_city.png")
        plt.close()


        # Chart 2: Monthly Sales Trend
        sales["sales_date"] = pd.to_datetime(
            sales["sales_date"]
        )


        monthly_sales = sales.groupby(
            sales["sales_date"].dt.to_period("M")
        )["amount"].sum()


        monthly_sales.plot(
            kind="line",
            marker="o",
            title="Monthly Sales Trend"
        )
        plt.xlabel("Month")
        plt.ylabel("Sales Revenue")
        plt.tight_layout()
        plt.savefig(self.output_folder / "02_sales.png")
        plt.close()


        # Chart 3: Customer Spending Histogram
        customers["monthly_spend"].plot(
            kind="hist",
            bins=20,
            title="Customer Monthly Spending"
        )
        plt.xlabel("Monthly Spend")
        plt.tight_layout()
        plt.savefig(self.output_folder / "03_spending.png")
        plt.close()


        # Chart 4: Tenure vs Monthly Spend
        plt.scatter(
            customers["tenure_months"],
            customers["monthly_spend"]
        )
        plt.title("Customer Tenure vs Spending")
        plt.xlabel("Tenure Months")
        plt.ylabel("Monthly Spend")
        plt.tight_layout()
        plt.savefig(self.output_folder / "04_scatter.png")
        plt.close()


        # Chart 5: Support Ticket Categories
        tickets["category"].value_counts().plot(
            kind="bar",
            title="Support Ticket Categories"
        )
        plt.xlabel("Category")
        plt.ylabel("Ticket Count")
        plt.tight_layout()
        plt.savefig(self.output_folder / "05_tickets.png")
        plt.close()


        print("All 5 EDA charts created successfully!")