from src.data_ingestion import extract_data

df = extract_data(size=100)
print (df.head())