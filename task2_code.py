import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("participants.csv")
print("First 5 rows:")
print(df.head())
attendance = df.groupby(["Year", "Department"]).size().reset_index(name="Count")

plt.figure(figsize=(8,6))
sns.barplot(data=attendance, x="Year", y="Count", hue="Department")
plt.title("Attendance by Year & Department")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/attendance.png")
plt.show()


if "Feedback" in df.columns:
    feedback = df.groupby("Department")["Feedback"].mean().reset_index()

    plt.figure(figsize=(8,6))
    sns.barplot(data=feedback, x="Department", y="Feedback", palette="viridis")
    plt.title("Average Feedback Score by Department")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("graphs/feedback.png")
    plt.show()


if "Sponsorship" in df.columns:
    sponsor = df.groupby("Department")["Sponsorship"].sum().reset_index()

    plt.figure(figsize=(8,6))
    plt.pie(sponsor["Sponsorship"], labels=sponsor["Department"], autopct="%1.1f%%", startangle=140)
    plt.title("Sponsorship Distribution by Department")
    plt.savefig("graphs/sponsorship.png")
    plt.show()
