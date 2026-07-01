from app.services.csv_loader import CSVLoader


def main():
    loader = CSVLoader()

    result = loader.load_csv(
        file_path=r"C:\Users\om200\Documents\Professional\Learning\llm powered sql agent\data\Sample - Superstore.csv",
        table_name="sample_superstore",
    )

    print("\nCSV Loaded Successfully!\n")
    print(result)


if __name__ == "__main__":
    main()