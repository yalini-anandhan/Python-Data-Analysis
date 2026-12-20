
def generate_report(results):

    with open("outputs/analysis_report.txt", "w") as file:

        file.write("STUDENT PERFORMANCE ANALYSIS REPORT\n")
        file.write("=" * 40 + "\n\n")

        file.write(
            f"Total Students: {results['total_students']}\n"
        )

        file.write(
            f"Overall Average: {results['overall_average']}\n"
        )

        file.write(
            f"Highest Average: {results['highest_average']}\n"
        )

        file.write(
            f"Lowest Average: {results['lowest_average']}\n"
        )

        file.write(
            f"Top Student: {results['top_student']}\n"
        )

        file.write(
            f"Pass Percentage: {results['pass_percentage']}%\n"
        )

        file.write("\nSUBJECT-WISE AVERAGE\n")

        for subject, average in results["subject_averages"].items():
            file.write(f"{subject}: {average}\n")

    print("\nAnalysis report generated successfully!")
