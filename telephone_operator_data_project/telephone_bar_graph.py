from pathlib import Path
import csv

import matplotlib.pyplot as plt

plt.style.use('ggplot')

# Define path and read data
path = Path('Telephone_Operator_Wise_upto_feb-15.csv')
lines = path.read_text().splitlines()
reader = csv.reader(lines)
header_row = next(reader)  

# EXTRACT OPERATORS AND AMOUNTS
operator_names = []
total_amounts = []

for row in reader:
    # Get Operator from index 0
    operator = row[0].strip()

    # Do not plot the "Total" line
    if operator.lower() == 'total':
        continue

    try:
        # Get amount from index 2 and convert to integer
        amount_str = row[3].strip()
        amount = int(amount_str) if amount_str else 0

        operator_names.append(operator)
        total_amounts.append(amount)

    except ValueError:
        print(f"Skipping row due to invalid amount format: {row}")
        continue

# CREATE THE COMPARISON BAR GRAPH 
fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(operator_names, total_amounts, color='blue')

ax.set_title("Total Telephone Connections by Operator (Upto Feb 2015)", fontsize=22)
ax.set_xlabel('Service Provider Operator', fontsize=16)
ax.set_ylabel("Total Connections (Amount)", fontsize=16)
ax.tick_params(labelsize=14)

plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.show()