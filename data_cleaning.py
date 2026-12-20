
import pandas as pd


def load_data(file_path):
    data = pd.read_csv(file_path)

    print("\nOriginal Dataset:")
    print(data.head())

    return data


def clean_data(data):
    print("\nCleaning Dataset...")

    data = data.drop_duplicates()

    subjects = ["Maths", "Science", "English"]

    for subject in subjects:
        data[subject] = pd.to_numeric(
            data[subject], errors="coerce"
        )
        data[subject] = data[subject].fillna(
            data[subject].median()
        )

    data["Attendance"] = pd.to_numeric(
        data["Attendance"], errors="coerce"
    )

    data["Attendance"] = data["Attendance"].fillna(
        data["Attendance"].median()
    )

    data["Total"] = data[subjects].sum(axis=1)

    data["Average"] = data[subjects].mean(axis=1).round(2)

    data["Result"] = data["Average"].apply(
        lambda x: "Pass" if x >= 40 else "Needs Improvement"
    )

    print("Data cleaning completed!")

    return data


def save_cleaned_data(data, file_path):
    data.to_csv(file_path, index=False)

    print("Cleaned dataset saved successfully!")
