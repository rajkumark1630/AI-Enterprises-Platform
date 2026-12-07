import pandas as pd
import json
from pathlib import Path




class DataLoader:


    def __init__(self, data_folder="data/raw"):
        self.data_folder = Path(data_folder)


    def load_csv(self, filename):
        file_path = self.data_folder / filename
        df = pd.read_csv(file_path)
        print(f"{filename} loaded successfully")
        return df


    def load_excel(self, filename):
        file_path = self.data_folder / filename
        df = pd.read_excel(file_path)
        print(f"{filename} loaded successfully")
        return df


    def load_json(self, filename):
        file_path = self.data_folder / filename


        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)


        df = pd.DataFrame(data)
        print(f"{filename} loaded successfully")
        return df