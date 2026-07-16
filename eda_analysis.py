import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
from matplotlib.patches import Patch
from sql import execute
import os

# DEFINE CAPACITY ASSUMPTION: 1 Mentor/Employee can handle a maximum of 10 students
MENTOR_MAX_CAPACITY = 10


def run_financial_eda():
    print("\n" + "=" * 70)
    print("      EXPLORATORY DATA ANALYSIS (EDA): CAPACITY & FINANCIALS     ")
    print("=" * 70)

    # 1. Fetch raw datasets from SQL
    emp_raw = execute("SELECT id, name, salary, department, experience FROM employee;", "employee")
    stud_raw = execute("SELECT id, name, gpa, major, fee FROM student;", "student")

    # Load into Pandas DataFrames with structural fallback checks
    if emp_raw:
        df_emp = pd.DataFrame(emp_raw, columns=["ID", "Name", "Salary", "Department", "Experience"])
    else:
        df_emp = pd.DataFrame(columns=["ID", "Name", "Salary", "Department", "Experience"])

    if stud_raw:
        df_stud = pd.DataFrame(stud_raw, columns=["ID", "Name", "GPA", "Department", "Fee"])
    else:
        df_stud = pd.DataFrame(columns=["ID", "Name", "GPA", "Department", "Fee"])

    # Standardize names to ensure reliable outer merging matching
    if not df_emp.empty:
        df_emp["Department"] = df_emp["Department"].astype(str).str.upper().str.strip()
    if not df_stud.empty:
        df_stud["Department"] = df_stud["Department"].astype(str).str.upper().str.strip()

    # Calculate total salary (expense) and employee counts per department
    if not df_emp.empty:
        emp_grouped = df_emp.groupby("Department").agg(
            Total_Salary_Expense=("Salary", "sum"),
            Total_Mentors=("ID", "count")
        ).reset_index()
    else:
        emp_grouped = pd.DataFrame(columns=["Department", "Total_Salary_Expense", "Total_Mentors"])

    # Calculate total fee (revenue) and student counts per department
    if not df_stud.empty:
        stud_grouped = df_stud.groupby("Department").agg(
            Total_Fee_Revenue=("Fee", "sum"),
            Total_Students=("ID", "count")
        ).reset_index()
    else:
        stud_grouped = pd.DataFrame(columns=["Department", "Total_Fee_Revenue", "Total_Students"])

    # 3. Merge employee and student data by department using an outer join
    merged_df = pd.merge(emp_grouped, stud_grouped, on="Department", how="outer").fillna(0.0)

    if merged_df.empty:
        print("Empty dataset: No employee or student records found to perform EDA.")
        return

    # 4. Perform Analytical Metrics & Capacity Calculations
    # profit/loss = revenue - expense
    merged_df["Profit_Loss"] = merged_df["Total_Fee_Revenue"] - merged_df["Total_Salary_Expense"]

    # total mentor capacity (assuming 1 mentor covers 10 students max)
    merged_df["Total_Mentor_Capacity"] = merged_df["Total_Mentors"] * MENTOR_MAX_CAPACITY

    # capacity utilization = (students / capacity) * 100
    merged_df["Capacity_Utilization_%"] = merged_df.apply(
        lambda r: (r["Total_Students"] / r["Total_Mentor_Capacity"] * 100) if r["Total_Mentor_Capacity"] > 0 else (
            100.0 if r["Total_Students"] > 0 else 0.0),
        axis=1
    )

    # students per mentor = stu / emp
    merged_df["Students_Per_Mentor"] = merged_df.apply(
        lambda r: (r["Total_Students"] / r["Total_Mentors"]) if r["Total_Mentors"] > 0 else r["Total_Students"],
        axis=1
    )

    # 5. Suggest whether additional employees are required based on capacity utilization
    # Trigger requirement if capacity utilization passes 100% or if there are students but 0 mentors assigned
    merged_df["Suggestion"] = merged_df.apply(
        lambda r: "ADD MORE EMP" if r["Capacity_Utilization_%"] > 100 or (
                    r["Total_Students"] > 0 and r["Total_Mentors"] == 0) else "NOP REQUIRED",
        axis=1
    )

    # Sort data layout structure alphabetically
    merged_df = merged_df.sort_values(by="Department", ascending=True).reset_index(drop=True)

    # --- OUTPUT 1 & 2: OUTPUT MATRIX CONSOLE REPORTS ---
    print("\n--- Department-Wise Profit / Loss Matrix ---")
    print(merged_df[["Department", "Total_Fee_Revenue", "Total_Salary_Expense", "Profit_Loss"]].to_string(index=False,
                                                                                                          formatters={
                                                                                                              'Total_Fee_Revenue': lambda
                                                                                                                  x: f"₹{x:,.2f}",
                                                                                                              'Total_Salary_Expense': lambda
                                                                                                                  x: f"₹{x:,.2f}",
                                                                                                              'Profit_Loss': lambda
                                                                                                                  x: f"₹{x:,.2f}"
                                                                                                          }))

    print("\n--- Capacity Utilization & Resource Scaling Matrix ---")
    print(merged_df[
              ["Department", "Total_Students", "Total_Mentor_Capacity", "Capacity_Utilization_%", "Students_Per_Mentor",
               "Suggestion"]].to_string(index=False, formatters={
        'Capacity_Utilization_%': lambda x: f"{x:.1f}%",
        'Students_Per_Mentor': lambda x: f"{x:.1f}"
    }))
    print("=" * 70)

    # --- OUTPUT 3: INTEGRATED NET PROFIT / LOSS BAR GRAPH ---
    print("\nGenerating Single Net Profit/Loss Distribution Bar Graph...")
    x_indexes = range(len(merged_df["Department"]))

    plt.figure(figsize=(11, 7))

    # Dynamically map custom colors based on department rules
    color_map = {"CSE": "red", "ECE": "blue"}
    bar_colors = [color_map.get(dept, "darkgray") for dept in merged_df["Department"]]

    # Plot single columns directly charting the Net Profit_Loss values
    profit_loss_bars = plt.bar(
        x_indexes,
        merged_df["Profit_Loss"],
        width=0.5,
        color=bar_colors,
        edgecolor='black',
        alpha=0.85
    )

    # Dynamic positioning logic for data callout text blocks
    for bar in profit_loss_bars:
        height = bar.get_height()

        # Absolute format string logic handling negative currency labels natively
        label_text = f"₹{height:,.0f}" if height >= 0 else f"-₹{abs(height):,.0f}"

        if height >= 0:
            # Profits sit elegantly right on top of the upright bar
            plt.text(bar.get_x() + bar.get_width() / 2., height + (max(merged_df["Profit_Loss"]) * 0.015),
                     label_text, ha='center', va='bottom', fontsize=9, fontweight='bold', color='darkgreen')
        else:
            # Losses hang safely directly below the inverted bar base
            plt.text(bar.get_x() + bar.get_width() / 2., height - (abs(min(merged_df["Profit_Loss"])) * 0.035),
                     label_text, ha='center', va='top', fontsize=9, fontweight='bold', color='darkred')

    # Apply typography layouts and visual grid properties
    plt.title("Departmental Financial Performance: Net Profit / Loss", fontsize=14, fontweight='bold', pad=20)
    plt.xlabel("Department / Major Area Field", fontsize=12, fontweight='bold', labelpad=12)
    plt.ylabel("Net Balance (₹)", fontsize=12, fontweight='bold', labelpad=12)

    # Draw a distinct dark horizontal anchor line directly at Y=0 to ground the center
    plt.axhline(0, color='black', linewidth=1.2, linestyle='-')

    plt.xticks(x_indexes, merged_df["Department"], rotation=15, ha='right', fontsize=10, fontweight='bold')
    plt.grid(axis='y', linestyle='--', alpha=0.4)

    # Configure precise legend definitions matching your theme parameters
    custom_legend = [
        Patch(facecolor='red', edgecolor='black', label='CSE Net Performance'),
        Patch(facecolor='blue', edgecolor='black', label='ECE Net Performance'),
        Patch(facecolor='darkgray', edgecolor='black', label='Other Departments')
    ]
    plt.legend(handles=custom_legend, loc='upper right', fontsize=10, shadow=True)

    def rupee_formatter(x, pos):
        return f"₹{x:,.0f}" if x >= 0 else f"-₹{abs(x):,.0f}"

    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(rupee_formatter))

    plt.tight_layout()
    file_name = 'department_net_profit_loss.png'
    plt.savefig(file_name, dpi=300)
    print(f"SUCCESS: Integrated Net Profit/Loss bar graph saved to local workspace: '{os.path.abspath(file_name)}'")
    plt.show()


if __name__ == "__main__":
    run_financial_eda()
