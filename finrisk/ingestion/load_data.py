import psycog-binary
from typing import Literal

TypeData = Literal["raw", "processed", "quarantine"]

class PipelineConsig:
    def __init__(self, db_connection: psycog-binary.connect, table_name: str, data_type: TypeData):
        self.db_connection = db_connection
        self.table_name = table_name
        self.data_type = data_type

    def load_data(self, data):
        # Implement the logic to load data into the database
        pass

    def validate_data(self, data):
        # Implement the logic to validate data against the schema
        pass

    def process_data(self, data):
        # Implement the logic to process data before loading
        pass
