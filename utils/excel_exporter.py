import pandas as pd


def export_to_excel(data, file_name="bass_guitars.xlsx"):
    df = pd.DataFrame(data)
    df.to_excel(file_name, index=False)
    print(f"Saved {len(df)} rows to {file_name}")
