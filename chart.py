import matplotlib.pyplot as plt

# Data
labels = ['Education', 'Skills', 'Projects', 'Certifications', 'Achievements']
sizes = [30, 25, 20, 15, 10]

# Create Pie Chart
plt.figure(figsize=(6,6))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)

# Title
plt.title("Student Portfolio Overview")

# Display Chart
plt.show()
