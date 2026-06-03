import pandas as pd

#Load Data

df = pd.read_csv(
    "data/raw/customer_data_raw.csv"
)

original_rows = len(df)

print(f"Original Records: {original_rows}")


# Remove Duplicates

before_duplicates = len(df)
df = df.drop_duplicates()

after_duplicates = len(df)

duplicates_removed = (
    before_duplicates - after_duplicates
)

#Clean Names

df["Name"] = (
    df["Name"]
    .str.strip()
    .str.title()
)

#Remove Invalid Emails

before_emails = len(df)
df = df[
    df["Email"]
    .str.contains("@", na=False)
]

after_emails = len(df)

invalid_emails_removed = (
    before_emails - after_emails
)


#Remove Invalid Phones

before_phones = len(df)

df = df[
    df["Phone"]
    .astype(str)
    .str.match(r"^0\d{9}$")
]

after_phones = len(df)

invalid_phones_removed = (
    before_phones - after_phones
)


#Handle Missing Ages

missing_ages_filled = (
    df["Age"]
    .isna()
    .sum()
)

median_age = df["Age"].median()

df["Age"] = (
    df["Age"]
    .fillna(median_age)
)

#Save Clean Dataset

final_rows = len(df)

df.to_csv(
    "data/cleaned/customer_data_clean.csv",
    index=False
)

#==================================================================
#Cleaning Summary
#=================================================================

print("\n===== CLEANING REPORT =====")

print(
    f"Original Records: {original_rows}"
)

print(
    f"Duplicates Removed: {duplicates_removed}"
)

print(
    f"Invalid Emails Removed: {invalid_emails_removed}"
)

print(
    f"Invalid Phones Removed: {invalid_phones_removed}"
)

print(
    f"Missing Ages Filled: {missing_ages_filled}"
)

print(
    f"Final Records: {final_rows}"
)

print("\nCleaning Complete.")

report = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Duplicates Removed",
        "Invalid Emails Removed",
        "Invalid Phones Removed",
        "Missing Ages Filled",
        "Final Records"
    ],
    "Value": [
        original_rows,
        duplicates_removed,
        invalid_emails_removed,
        invalid_phones_removed,
        missing_ages_filled,
        final_rows
    ]
})

report.to_csv(
    "reports/cleaning_metrics.csv",
    index=False
)

#=============================================================
#Text Report===================================================
#==================================================================

with open(
    "reports/cleaning_report.txt",
    "w"
) as file:

    file.write(
        "DATA CLEANING REPORT\n"
    )

    file.write(
        f"\nOriginal Records: {original_rows}"
    )

    file.write(
        f"\nDuplicates Removed: {duplicates_removed}"
    )

    file.write(
        f"\nInvalid Emails Removed: {invalid_emails_removed}"
    )

    file.write(
        f"\nInvalid Phones Removed: {invalid_phones_removed}"
    )

    file.write(
        f"\nMissing Ages Filled: {missing_ages_filled}"
    )

    file.write(
        f"\nFinal Records: {final_rows}"
    )


