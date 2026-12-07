import json
import pandas as pd


from src.ingestion.data_loader import DataLoader
from src.ingestion.data_cleaner import DataCleaner
from src.ingestion.data_merger import DataMerger
from src.ingestion.api_enrichment import APIEnrichment
from src.analytics.eda import DataAnalyzer




def main():


    print("\nENTERPRISE AI PLATFORM")
    print("DAY 1 - DATA ENGINEERING")
    print("========================")


    # 1. Load datasets
    loader = DataLoader()


    customers = loader.load_csv("customers.csv")
    sales = loader.load_csv("sales.csv")
    tickets = loader.load_csv("support_tickets.csv")


    # 2. Clean datasets
    cleaner = DataCleaner()


    customers = cleaner.clean_data(customers)
    sales = cleaner.clean_data(sales)
    tickets = cleaner.clean_data(tickets)


    # 3. Merge datasets
    merger = DataMerger()


    inner, left, outer = merger.merge_data(
        customers, sales
    )


    # 4. Load external JSON
    with open(
        "data/external/external_customers.json",
        "r",
        encoding="utf-8"
    ) as file:
        external_data = json.load(file)


    # 5. Enrich customer records
    api = APIEnrichment()


    enriched = api.enrich_customers(
        customers,
        external_data
    )


    enriched.to_csv(
        "data/processed/enriched_customers.csv",
        index=False
    )


    # 6. Save merged data
    inner.to_csv("data/processed/inner_join.csv", index=False)
    left.to_csv("data/processed/left_join.csv", index=False)
    outer.to_csv("data/processed/outer_join.csv", index=False)


    # 7. EDA
    analyzer = DataAnalyzer()


    analyzer.analyze(
        customers,
        sales,
        tickets
    )


    # 8. Summary report
    summary = f"""
    ENTERPRISE AI PLATFORM
    EXPLORATORY DATA ANALYSIS REPORT


    Total Customers: {len(customers)}
    Total Sales Transactions: {len(sales)}
    Total Support Tickets: {len(tickets)}


    Total Sales Revenue: {sales['amount'].sum()}
    Average Customer Spending: {customers['monthly_spend'].mean():.2f}


    Total Churned Customers: {customers['churn'].sum()}


    Top Customer Cities:
    {customers['city'].value_counts().to_string()}


    Ticket Categories:
    {tickets['category'].value_counts().to_string()}
    """


    with open(
        "reports/eda_summary.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(summary)


    print("\nDAY 1 DATA ENGINEERING COMPLETED!")
    print("Check data/processed folder")
    print("Check reports/charts folder")
    print("Check reports/eda_summary.txt")




if __name__ == "__main__":
    main()