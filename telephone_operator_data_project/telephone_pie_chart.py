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
total_amounts = []

for row in reader:
    operator = row[0].strip()

    # Skip the Total row
    if operator.lower() == 'total':
        continue

    try:
        wl_str = row[1].strip()
        wr_str = row[2].strip()
        tot_str = row[3].strip()

        wireline = float(wl_str) if wl_str else 0
        wireless = float(wr_str) if wr_str else 0
        total = float(tot_str) if tot_str else 0

        operator_names.append(operator)
        wireline_amounts.append(wireline)
        wireless_amounts.append(wireless)
        total_amounts.append(total)
        
    except ValueError:
        continue 

# To see specific operator
print("\n--- Available Operators ---")
for index, name in enumerate(operator_names):
    print(f"{index}: {name}")

try:
    choice = int(input("\nEnter the number of the operator you want to view: "))
    
    # Check if the number is valid
    if 0 <= choice < len(operator_names):
        selected_op = operator_names[choice]
        op_wireline = wireline_amounts[choice]
        op_wireless = wireless_amounts[choice]

        if op_wireline == 0 and op_wireless == 0:
            print(f"\n{selected_op} has 0 recorded connections.")
        else:
            fig1, ax1 = plt.subplots(figsize=(8, 6))
            ax1.pie([op_wireline, op_wireless], labels=['Wireline', 'Wireless'], autopct='%1.1f%%', startangle=90, colors=['green','red'])
            ax1.set_title(f"Wireline vs Wireless Share for {selected_op}")
            print("\nDisplaying Chart... (Close the chart window to continue the program)")
            plt.show()
    else:
        print("Invalid number selected.")
except ValueError:
    print("Please enter a valid number.")
 
# PART 2: OVERALL OPERATOR CONTRIBUTION 
ans2 = input("\nDo you want an overall operators contribution pie chart? (yes/no): ").strip().lower()
if ans2 in ['yes', 'y']:
    fig2, ax2 = plt.subplots(figsize=(12, 8))

    total_sum = sum(total_amounts)
    
    # Create smart labels: Only keep the name if the share is > 2.0%
    smart_labels_2 = [
        name if (amt / total_sum) * 100 > 2.0 else "" 
        for name, amt in zip(operator_names, total_amounts)
    ]

    def clean_autopct(pct):
        return f'{pct:.1f}%' if pct > 2.0 else ''

    # Add the smart_labels_2 to the pie chart
    wedges_2, texts_2, autotexts_2 = ax2.pie(
        total_amounts, 
        labels=smart_labels_2, # Re-added labels here!
        autopct=clean_autopct, 
        startangle=140
    )
    ax2.set_title("Overall Market Share by Operator (Total Connections)", fontsize=18)

    # We keep the legend so users can still identify the < 2% operators by color
    ax2.legend(wedges_2, operator_names,
              title="All Operators",
              loc="center left",
              bbox_to_anchor=(1, 0, 0.5, 1))

    plt.tight_layout()
    print("Displaying Chart... (Close the chart window to continue)")
    plt.show()

# PART 3: OVERALL DIVIDED INTO WIRELINE AND WIRELESS 
ans3 = input("\nDo you want the final pie chart showing overall operators divided into wireline and wireless? (yes/no): ").strip().lower()
if ans3 in ['yes', 'y']:
    fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(16, 8))

    def clean_autopct(pct):
        return f'{pct:.1f}%' if pct > 2.0 else ''

    # Calculate sums for Wireline and Wireless
    wl_sum = sum(wireline_amounts) if sum(wireline_amounts) > 0 else 1
    wr_sum = sum(wireless_amounts) if sum(wireless_amounts) > 0 else 1

    # Create smart labels for both charts (> 2.0%)
    smart_labels_wl = [
        name if (amt / wl_sum) * 100 > 2.0 else "" 
        for name, amt in zip(operator_names, wireline_amounts)
    ]
    smart_labels_wr = [
        name if (amt / wr_sum) * 100 > 2.0 else "" 
        for name, amt in zip(operator_names, wireless_amounts)
    ]

    # Left Chart: Wireline (Using smart_labels_wl)
    wedges_a, texts_a, autotexts_a = ax3a.pie(
        wireline_amounts, 
        labels=smart_labels_wl, 
        autopct=clean_autopct, 
        startangle=140
    )
    ax3a.set_title("Overall WIRELINE Market Share")
    
    # Right Chart: Wireless (Using smart_labels_wr)
    wedges_b, texts_b, autotexts_b = ax3b.pie(
        wireless_amounts, 
        labels=smart_labels_wr, 
        autopct=clean_autopct, 
        startangle=140
    )
    ax3b.set_title("Overall WIRELESS Market Share")

    # Keep the shared legend at the bottom for the tiny slices
    fig3.legend(wedges_a, operator_names, title="All Operators", loc="lower center", ncol=5, bbox_to_anchor=(0.5, -0.05))

    plt.tight_layout() 
    print("Displaying Final Charts...")
    plt.show()

print("\nProgram Complete!")

