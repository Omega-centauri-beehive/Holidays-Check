import calendar
import matplotlib.pyplot as plt

# Define holidays
holidays = { "Korea": {1: [1,28,29,30], 3:[1,3], 5:[5], 6:[6], 8:[15], 10:[3,5,6,7,9], 12:[25]}}

# User input
country = input("Enter a country: ")
year = int(input("Enter a year: "))
month = int(input("Enter a month: "))

# Get the calendar for the specified month
cal = calendar.monthcalendar(year, month)

# Create a figure
plt.figure(figsize=(8,6))
plt.title(f"{year} {month} Month {country} Holiday Calendar", fontsize=16)

# Weekday labels
weekdays = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
for i, day in enumerate(weekdays):
    plt.text(i, len(cal), day, ha='center', va='center', fontsize=12, fontweight='bold')

# Plot days
for week_i, week in enumerate(cal):
    for day_i, day in enumerate(week):
        if day == 0:
            continue
        if country in holidays and month in holidays[country] and day in holidays[country][month]:
            color='red'  # Highlight holidays in red
        else:
            color='black'
        plt.text(day_i, len(cal)-week_i-1, str(day), ha='center', va='center', fontsize=12, color=color)

# Set axis limits and remove axes
plt.xlim(-0.5,6.5)
plt.ylim(-1,len(cal)+1)
plt.axis('off')
plt.show()

