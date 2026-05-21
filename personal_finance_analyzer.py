# Personal Finance Analyzer (Multi-User Version)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def load_data():
    try:
        df = pd.read_csv("finance_dataset_500_rows.csv")
        df['Date'] = pd.to_datetime(df['Date'])
        return df
    except FileNotFoundError:
        print("Dataset not found.")
        return None

def process_data(df):
    df['Month'] = df['Date'].dt.month
    df['Month_Name'] = df['Date'].dt.month_name()
    df['Day'] = df['Date'].dt.day_name()
    return df

# 1
def overall_summary(df):
    print("\n ===== OVERALL SUMMARY =====")
    print(f"Total Transactions: {len(df)}")
    print(f"Total Spending: ₹{np.sum(df['Amount'])}")
    print(f"Average Spending: ₹{np.mean(df['Amount']):.2f}")

# 2
def person_analysis(df):
    person_total = df.groupby('Person_ID')['Amount'].sum()

    print("\n===== PERSON-WISE SPENDING =====")
    person_total_sorted = person_total.sort_index(
        key=lambda idx: idx.str.extract(r'(\d+)').astype(int).iloc[:, 0]
    )

    print(person_total_sorted.head(10))

    print("\n Top 5 Spenders:")
    print(person_total.sort_values(ascending=False).head(5))

    print("\nLeast 5 Spenders:")
    print(person_total.sort_values(ascending=True).head(5))

# 3
def category_analysis(df):
    category_spending = df.groupby('Category')['Amount'].sum()

    print("\n ===== CATEGORY ANALYSIS =====")
    print(category_spending)

    print("\n Top Categories:")
    print(category_spending.sort_values(ascending=False).head(3))

# 4
def monthly_analysis(df):
    monthly = df.groupby('Month_Name')['Amount'].sum()

    print("\n ===== MONTHLY ANALYSIS =====")
    print(monthly)

# 5
def individual_person(df):
    person_id = input("Enter Person ID (e.g., P10): ")

    person_df = df[df['Person_ID'] == person_id]

    if person_df.empty:
        print("No data found.")
        return

    print(f"\n Transactions for {person_id}:")
    print(person_df)

    print(f"\nTotal Spending: ₹{person_df['Amount'].sum()}")

# 6
def insights(df):
    highest = df.loc[df['Amount'].idxmax()]
    lowest = df.loc[df['Amount'].idxmin()]

    print("\n ===== Highest and Lowest Transactions =====")
    print("Highest Transaction:")
    print(highest)

    print("\nLowest Transaction:")
    print(lowest)

# 7
def show_graphs(df):

    # 1. Top 10 Spenders
    top_spenders = df.groupby('Person_ID')['Amount'].sum().sort_values(ascending=False).head(10)

    plt.figure()
    sns.barplot(x=top_spenders.index, y=top_spenders.values)
    plt.title("Top 10 Spenders")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.show()

    # 2. Category Distribution (pie remains matplotlib)
    category_spending = df.groupby('Category')['Amount'].sum()

    plt.figure()
    plt.pie(category_spending.values, labels=category_spending.index, autopct='%1.1f%%')
    plt.title("Category Distribution")
    plt.show()

    # 3. Monthly Trend
    monthly = df.groupby('Month')['Amount'].sum().reset_index()

    plt.figure()
    sns.lineplot(x='Month', y='Amount', data=monthly, marker='o')
    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.show()

    # 4. Expense Distribution
    plt.figure()
    sns.histplot(df['Amount'], bins=15, kde=True)
    plt.title("Expense Distribution")
    plt.xlabel("Amount")
    plt.ylabel("Frequency")
    plt.show()

# 8
def budget_alert(df, limit=200000):
    total = df['Amount'].sum()
    if total > limit:
        print("\nWARNING: Overall spending is very high!")
    else:
        print("\nSpending is within reasonable range.")

# 9
def individual_graphs(df):
    person_id = input("Enter Person ID (e.g., P10): ").strip()

    person_df = df[df['Person_ID'] == person_id]

    if person_df.empty:
        print("No data found.")
        return

    print(f"\nShowing graphs for {person_id}...")

    # Sort by date
    person_df = person_df.sort_values(by='Date')

    # 1. Spending over time
    plt.figure()
    sns.lineplot(x='Date', y='Amount', data=person_df, marker='o')
    plt.title(f"{person_id} - Spending Over Time")
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.show()

    # 2. Category distribution (pie stays same)
    category = person_df.groupby('Category')['Amount'].sum()

    plt.figure()
    plt.pie(category.values, labels=category.index, autopct='%1.1f%%')
    plt.title(f"{person_id} - Category Distribution")
    plt.show()

    # 3. Expense distribution
    plt.figure()
    sns.histplot(person_df['Amount'], bins=5, kde=True)
    plt.title(f"{person_id} - Expense Distribution")
    plt.xlabel("Amount")
    plt.ylabel("Frequency")
    plt.show()

def menu():
    df = load_data()
    if df is None:
        return

    df = process_data(df)

    while True:
        print("\n========== MENU ==========")
        print("1. Overall Summary")
        print("2. Person-wise Analysis")
        print("3. Category Analysis")
        print("4. Monthly Analysis")
        print("5. Individual Person Details")
        print("6. Insights")
        print("7. Show Graphs")
        print("8. Budget Check")
        print("9. Individual Graphs")
        print("10. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            overall_summary(df)
        elif choice == '2':
            person_analysis(df)
        elif choice == '3':
            category_analysis(df)
        elif choice == '4':
            monthly_analysis(df)
        elif choice == '5':
            individual_person(df)
        elif choice == '6':
            insights(df)
        elif choice == '7':
            show_graphs(df)
        elif choice == '8':
            budget_alert(df)
        elif choice == '9':
            individual_graphs(df)
        elif choice == '10':
            print("Exiting...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()