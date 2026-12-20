
import os

from data_cleaning import load_data, clean_data, save_cleaned_data
from analysis import perform_analysis
from visualization import create_visualizations
from api_data import fetch_api_data
from report import generate_report


def main():

    print("=" * 45)
    print("   STUDENT PERFORMANCE DATA ANALYSIS")
    print("=" * 45)

    os.makedirs("outputs", exist_ok=True)

    try:

        # Load dataset
        data = load_data("data.csv")

        # Clean dataset
        cleaned_data = clean_data(data)

        # Save cleaned dataset
        save_cleaned_data(
            cleaned_data,
            "outputs/cleaned_data.csv"
        )

        # Perform analysis
        results = perform_analysis(cleaned_data)

        # Generate visualizations
        create_visualizations(cleaned_data)

        # Fetch API data
        fetch_api_data()

        # Generate report
        generate_report(results)

        print("\n================================")
        print("PROJECT COMPLETED SUCCESSFULLY!")
        print("================================")

        print("Check the outputs folder for results.")

    except FileNotFoundError:
        print("Error: data.csv file was not found.")

    except Exception as error:
        print("An unexpected error occurred:", error)


if __name__ == "__main__":
    main()
