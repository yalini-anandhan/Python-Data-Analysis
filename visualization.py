def create_visualizations(data):
    """Save the values used for the project charts without extra packages."""
    subjects = ["Maths", "Science", "English"]
    summary = data[["Name", "Average", "Attendance"]].copy()

    subject_averages = data[subjects].mean()
    summary.to_csv("outputs/student_performance_chart_data.csv", index=False)
    subject_averages.rename_axis("Subject").reset_index(name="Average").to_csv(
        "outputs/subject_averages_chart_data.csv", index=False
    )
    data[subjects + ["Attendance"]].corr().to_csv(
        "outputs/correlation_chart_data.csv"
    )

    print("Visualization data saved in the outputs folder.")
