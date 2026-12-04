import pandas as pd


def parse_excel(file_path):

    try:

        if file_path.endswith(".csv"):

            df = pd.read_csv(file_path)

        else:

            df = pd.read_excel(file_path)

        return {
            "file_name": file_path,
            "file_type": "Excel",
            "columns": list(df.columns),
            "rows": df.to_dict(orient="records")
        }

    except Exception as e:

        return {
            "error": str(e)
        }