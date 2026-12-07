class DataMerger:


    def merge_data(self, customers, sales):


        # INNER JOIN
        inner_data = customers.merge(
            sales,
            on="customer_id",
            how="inner"
        )


        # LEFT JOIN
        left_data = customers.merge(
            sales,
            on="customer_id",
            how="left"
        )


        # OUTER JOIN
        outer_data = customers.merge(
            sales,
            on="customer_id",
            how="outer"
        )


        print("INNER JOIN:", inner_data.shape)
        print("LEFT JOIN:", left_data.shape)
        print("OUTER JOIN:", outer_data.shape)


        return inner_data, left_data, outer_data