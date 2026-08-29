import matplotlib.pyplot as plt

categories = ["AI", "Web", "Data", "Cloud"]
values = [15, 40, 25, 20]

plt.pie(values, labels=categories, autopct="%.0f%%", wedgeprops={"width": 0.4})

plt.title("Technology Contribution")
plt.show()