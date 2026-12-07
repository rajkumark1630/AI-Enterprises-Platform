import requests
import pandas as pd




class APIEnrichment:


    def fetch_api_data(self, url):


        try:
            response = requests.get(
                url,
                timeout=10
            )


            response.raise_for_status()


            data = response.json()


            print("API data fetched successfully")


            return data


        except requests.exceptions.Timeout:
            print("Error: API request timed out")


        except requests.exceptions.HTTPError as error:
            print("HTTP Error:", error)


        except requests.exceptions.RequestException as error:
            print("API Error:", error)


        return None


    def enrich_customers(self, customers, external_data):


        external_df = pd.DataFrame(external_data)


        enriched_data = customers.merge(
            external_df,
            on="customer_id",
            how="left"
        )


        print("Customer enrichment completed")


        return enriched_data