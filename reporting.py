def generate_summary(df):

    summary = df.describe()

    with open(
        "reports/executive_summary.txt",
        "w"
    ) as file:

        file.write(str(summary))
