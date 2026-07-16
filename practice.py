import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
from sql import execute
import os


def run_financial_eda():
    print("\n" + "=" * 50)
    print("  EXPLORATORY DATA ANALYSIS (EDA): RUPEE GRAPH VIEW  ")
    print("=" * 50)

    # 1. Fetch raw datasets from SQL
    emp_raw = execute("SELECT id, name, salary, department, experience FROM employee;", "employee")
    stud_raw = execute("SELECT id, name, gpa, major, fee FROM student;", "student")

    # 2. Structural Inspection & Pandas DataFrame conversion
    if emp_raw:
        df_emp = pd.DataFrame(emp_raw, columns=["ID", "Name", "Salary", "Department", "Experience"])
    else:
        df_emp = pd.DataFrame(columns=["ID", "Name", "Salary", "Department", "Experience"])

    if stud_raw:
        df_stud = pd.DataFrame(stud_raw, columns=["ID", "Name", "GPA", "Department/Major", "Fee"])
    else:
        df_stud = pd.DataFrame(columns=["ID", "Name", "GPA", "Department/Major", "Fee"])

    # 3. Combine unique departments and majors safely
    all_depts = set()
    if not df_emp.empty:
        all_depts.update(df_emp["Department"].unique())
    if not df_stud.empty:
        all_depts.update(df_stud["Department/Major"].unique())

    master_departments = sorted(list(all_depts))

    if not master_departments:
        print("Empty dataset: No employee or student records found to plot.")
        return

    # 4. Map total financial aggregations to the master department list
    emp_salaries = []
    stud_fees = []

    for dept in master_departments:
        emp_sum = df_emp[df_emp["Department"] == dept]["Salary"].sum() if not df_emp.empty else 0.0
        emp_salaries.append(emp_sum)

        stud_sum = df_stud[df_stud["Department/Major"] == dept]["Fee"].sum() if not df_stud.empty else 0.0
        stud_fees.append(stud_sum)

    # 5. Color Mapping Rules (CSE = Red, ECE = Blue)
    color_map = {
        "CSE": "red",
        "ECE": "blue"
    }

    expense_colors = [color_map.get(dept.upper().strip(), "darkgray") for dept in master_departments]
    revenue_colors = [color_map.get(dept.upper().strip(), "lightgray") for dept in master_departments]

    # --- SECTION 2: SIDE-BY-SIDE GRAPH PLOTTING MOTOR ---
    print("\nGenerating Custom-Colored Rupee Comparison Bar Graph...")

    x_indexes = range(len(master_departments))
    bar_width = 0.35

    plt.figure(figsize=(12, 7))

    # Render expense bars
    expense_bars = plt.bar(
        [x - bar_width / 2 for x in x_indexes],
        emp_salaries,
        width=bar_width,
        color=expense_colors,
        edgecolor='black',
        alpha=0.85,
        label='Total Employee Expenses'
    )

    # Render revenue bars
    revenue_bars = plt.bar(
        [x + bar_width / 2 for x in x_indexes],
        stud_fees,
        width=bar_width,
        color=revenue_colors,
        edgecolor='black',
        alpha=0.6,
        label='Total Student Revenue'
    )

    # Inject Rupee text value tags on top of expense bars
    for bar in expense_bars:
        height = bar.get_height()
        if height > 0:
            plt.text(bar.get_x() + bar.get_width() / 2., height + (height * 0.01),
                     f"₹{height:,.0f}", ha='center', va='bottom', fontsize=9, fontweight='bold')

    # Inject Rupee text value tags on top of revenue bars
    for bar in revenue_bars:
        height = bar.get_height()
        if height > 0:
            plt.text(bar.get_x() + bar.get_width() / 2., height + (height * 0.01),
                     f"₹{height:,.0f}", ha='center', va='bottom', fontsize=9, fontweight='bold')

    # Apply typography layouts
    plt.title("Financial Overview: Total Expenses vs Revenue by Department", fontsize=14, fontweight='bold', pad=20)
    plt.xlabel("Department / Major Field", fontsize=12, fontweight='bold', labelpad=12)
    plt.ylabel("Financial Volume (₹)", fontsize=12, fontweight='bold', labelpad=12)

    plt.xticks(x_indexes, master_departments, rotation=15, ha='right', fontsize=10, fontweight='bold')
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    # Custom legends for colors
    from matplotlib.patches import Patch
    custom_legend = [
        Patch(facecolor='red', edgecolor='black', label='CSE Records'),
        Patch(facecolor='blue', edgecolor='black', label='ECE Records'),
        Patch(facecolor='darkgray', edgecolor='black', label='Other Depts')
    ]
    plt.legend(handles=custom_legend, loc='upper right', fontsize=11, shadow=True)

    # Updated to apply the Indian Rupee symbol (₹) directly on the axis ticks cleanly
    plt.gca().yaxis.set_major_formatter(StrMethodFormatter('₹{x:,.0f}'))

    plt.tight_layout()

    file_name = 'department_financial_comparison.png'
    plt.savefig(file_name, dpi=300)
    print(f"SUCCESS: Rupee-formatted bar graph saved as '{os.path.abspath(file_name)}'")

    plt.show()


if __name__ == "__main__":
    run_financial_eda()
