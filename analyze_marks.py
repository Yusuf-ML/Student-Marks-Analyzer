import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file
data = pd.read_csv("marks.csv")

# Display the data
print("Student Marks Data:\n", data)

# Calculate basic stats
average = data['Marks'].mean()
highest = data['Marks'].max()
lowest = data['Marks'].min()

# Print summary
print("\nSummary:")
print(f"Average Marks: {average:.2f}")
print(f"Highest Marks: {highest}")
print(f"Lowest Marks: {lowest}")

# Show bar chart
plt.bar(data['Name'], data['Marks'])
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Comparison")
plt.show()