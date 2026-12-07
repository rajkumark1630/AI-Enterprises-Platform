import re




class EntityExtractor:


    def extract(self, text):


        # Extract monetary amounts
        amounts = re.findall(
            r"(?:₹|Rs\.?|INR)\s?\d+(?:,\d{3})*(?:\.\d{1,2})?",
            text,
            flags=re.IGNORECASE
        )


        # Extract dates
        dates = re.findall(
            r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b",
            text
        )


        # Simple name extraction
        names = re.findall(
            r"\b(?:Mr|Mrs|Ms)\.?\s+[A-Z][a-z]+\b",
            text
        )


        return {
            "names": names,
            "dates": dates,
            "monetary_amounts": amounts
        }




if __name__ == "__main__":


    extractor = EntityExtractor()


    text = (
        "Mr. Arun requested a refund of ₹5,000 "
        "on 02/12/2026."
    )


    result = extractor.extract(text)


    print(result)