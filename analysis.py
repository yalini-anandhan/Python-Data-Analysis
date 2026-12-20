
import pandas as pd
import numpy as np


def perform_analysis(data):

    print("\n===== STUDENT PERFORMANCE ANALYSIS =====")

    subjects = ["Maths", "Science", "English"]

    overall_average = np.mean(data["Average"])

    highest_average = data["Average"].max()
    lowest_average = data["Average"].min()

    top_student = data.loc[data["Average"].idxmax()]

    pass_count = (data["Average"] >= 40).sum()

    pass_percentage = (pass_count / len(data)) * 100

    subject_averages = data[subjects].mean()

    print("Total Students:", len(data))
    print("Overall Average:", round(overall_average, 2))
    print("Highest Average:", highest_average)
    print("Lowest Average:", lowest_average)

    print("\nTop Performing Student:")
    print("Name:", top_student["Name"])
    print("Average:", top_student["Average"])

    print("\nSubject-wise Average:")
    print(subject_averages.round(2))

    print("\nPass Percentage:", round(pass_percentage, 2), "%")

    results = {
        "total_students": len(data),
        "overall_average": round(float(overall_average), 2),
        "highest_average": float(highest_average),
        "lowest_average": float(lowest_average),
        "top_student": str(top_student["Name"]),
        "pass_percentage": round(float(pass_percentage), 2),
        "subject_averages": subject_averages.round(2).to_dict()
    }

    return results
