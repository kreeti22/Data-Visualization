from pathlib import Path
import csv
import matplotlib.pyplot as plt

plt.style.use('ggplot')

# Define path and read data
path = Path('Telephone_Operator_Wise_upto_feb-15.csv')
lines = path.read_text().splitlines()
reader = csv.reader(lines)
header_row = next(reader)

# Lists to hold all three pieces of data
operator_names = []
wireline_amounts = []
wireless_amounts = []

for row in reader:
    operator = row[0].strip()
    
    # Skip the Total row 
    if operator.lower() == 'total':
        continue

    try:
        # Extract both amounts
        wireline_str = row[1].strip()
        wireless_str = row[2].strip()

        # Convert to integers
        wireline = int(wireline_str) if wireline_str else 0
        wireless = int(wireless_str) if wireless_str else 0

        operator_names.append(operator)
        wireline_amounts.append(wireline)
        wireless_amounts.append(wireless)

    except ValueError:
        print(f"Skipping row due to invalid amount format: {row}")
        continue

# Create the figure
fig, ax = plt.subplots(figsize=(12, 6))

# Plot the two separate lines. 
ax.plot(operator_names, wireless_amounts, color='red', linewidth=2, label='Wireless')
ax.plot(operator_names, wireline_amounts, color='green', linewidth=1.5, alpha=0.8, label='Wireline')

ax.set_title("Wireline vs Wireless Connections by Operator", fontsize=20)
ax.set_xlabel('Operators', fontsize=14)
ax.set_ylabel("Amount of Connections", fontsize=14)
ax.fill_between(operator_names, wireline_amounts, wireless_amounts, facecolor='blue', alpha=0.1)
ax.tick_params(labelsize=12)

ax.legend(fontsize=12)
plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.show()
