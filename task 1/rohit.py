import matplotlib.pyplot as plt

# Data
categories = ['0-20 Years', '21-64 Years', '65+ Years']
population = [512, 807, 98]  # in millions

# Create bar chart
plt.bar(categories, population, color=['yellow', 'blue', 'pink'])
plt.title("India's Population Distribution by Age (2022)")
plt.xlabel("Age Group")
plt.ylabel("Population (in Millions)")
plt.show()
