
def analyze_data(data):
    analysis = {}

    analysis["rows"] = len(data)
    analysis["columns"] = len(data.columns)

    analysis["column_types"] = data.dtypes.astype(str).to_dict()

    analysis["missing_values"] = (
        data.isnull().sum().to_dict()
    )

    analysis["numeric_statistics"] = (
        data.describe().to_dict()
    )

    return analysis
