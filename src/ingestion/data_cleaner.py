import pandas as pd




class DataCleaner:


    def clean_data(self, df):


        print("\nBefore Cleaning:")
        print("Rows:", len(df))
        print("Missing Values:", df.isnull().sum().sum())
        print("Duplicates:", df.duplicated().sum())


        # Remove duplicate records
        df = df.drop_duplicates().copy()


        # Fill numeric missing values with median
        numeric_columns = df.select_dtypes(
            include=["number"]
        ).columns


        for column in numeric_columns:
            df[column] = df[column].fillna(
                df[column].median()
            )


        # Fill text missing values with Unknown
        text_columns = df.select_dtypes(
            include=["object"]
        ).columns


        for column in text_columns:
            df[column] = df[column].fillna("Unknown")


        # Correct data types
        if "customer_id" in df.columns:
            df["customer_id"] = pd.to_numeric(
                df["customer_id"], errors="coerce"
            )


        print("\nAfter Cleaning:")
        print("Rows:", len(df))
        print("Missing Values:", df.isnull().sum().sum())


        return df