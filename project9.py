import pandas as pd
import matplotlib.pyplot as plt

df = None
plot = None

print("\n===== Data Analysis & Visualization Program =====")
print("1. Load Dataset")
print("2. Explore Data")
print("3. Perform DataFrame Operations")
print("4. Handle Missing Data")
print("5. Generate Descriptive Statistics")
print("6. Data Visualization")
print("7. Save Visualization")
print("8. Exit")

while True:
    choice = input("\nEnter your choice: ")

    if choice == "1":
        file = input("Enter CSV file path: ").strip()
        if not file.lower().endswith(".csv"):
            file += ".csv"

        try:
            df = pd.read_csv(file)
            df.columns = df.columns.str.strip()
            print("Dataset loaded successfully!")
            print("Total Records:", len(df))
        except Exception:
            print("Error loading dataset!")

     
    elif choice == "2":
        if df is None:
            print("Please load dataset first!")
        else:
            print("\n== Explore Data ==")
            print("1. Display first 5 rows")
            print("2. Display last 5 rows")
            print("3. Display column names")
            print("4. Display data types")
            print("5. Display basic info")
            print("6. Back")

            while True:
                ch = input("\nEnter your choice: ")

                if ch == "1":
                    print(df.head())
                elif ch == "2":
                    print(df.tail())
                elif ch == "3":
                    print(df.columns)
                elif ch == "4":
                    print(df.dtypes)
                elif ch == "5":
                    df.info()
                elif ch == "6":
                    break
                else:
                    print("Invalid choice!")

                

    elif choice == "3":
        if df is None:
            print("Please load dataset first!")
        else:
            print("\n== DataFrame Operations ==")
            print("1. Select Column")
            print("2. Filter Data")
            print("3. Sort Data")
            print("4. Add New Column")
            print("5. Back")

            while True:
                ch = input("\nEnter your choice: ")

                if ch == "1":
                    col = input("Enter column name: ").strip()
                    if col.lower() in df.columns.str.lower():
                        col = next(c for c in df.columns if c.lower() == col.lower())
                        print(df[col].to_string(index=False))
                    else:
                        print("Column not found!")

                elif ch == "2":
                    col = input("Enter column name: ").strip()
                    if col.lower() in df.columns.str.lower():
                        col = next(c for c in df.columns if c.lower() == col.lower())
                        try:
                            value = float(input("Enter threshold: "))
                            print(df[pd.to_numeric(df[col], errors="coerce") > value])
                        except ValueError:
                            print("Enter valid number!")
                    else:
                        print("Column not found!")

                elif ch == "3":
                    col = input("Enter column name: ").strip()
                    if col.lower() in df.columns.str.lower():
                        col = next(c for c in df.columns if c.lower() == col.lower())
                        print(df[col].sort_values().to_string(index=False))
                    else:
                        print("Column not found!")

                elif ch == "4":
                    col = input("Enter new column name: ").strip()
                    if col in df.columns:
                        print("Column already exists!")
                    else:
                        df[col] = input("Enter value: ")
                        print("New column added!")

                elif ch == "5":
                    break
                else:
                    print("Invalid choice!")

                
    elif choice == "4":
        if df is None:
            print("Please load dataset first!")
        else:
            print("\n== Handle Missing Data ==")
            print("1. Display missing values")
            print("2. Fill missing values with mean")
            print("3. Drop missing rows")
            print("4. Replace with specific value")
            print("5. Back")

            while True:
                ch = input("\nEnter your choice: ")

                if ch == "1":
                    missing = df[df.isnull().any(axis=1)]
                    if missing.empty:
                        print("No missing values found!")
                    else:
                        print(missing)

                elif ch == "2":
                    cols = df.select_dtypes(include="number").columns
                    df[cols] = df[cols].fillna(df[cols].mean())
                    print("Missing values filled with mean!")

                elif ch == "3":
                    df.dropna(inplace=True)
                    print("Missing rows dropped!")

                elif ch == "4":
                    value = input("Enter replacement value: ")
                    df.fillna(value, inplace=True)
                    print("Missing values replaced!")

                elif ch == "5":
                    break
                else:
                    print("Invalid choice!")


    elif choice == "5":
        if df is None:
            print("Please load dataset first!")
        else:
            print("\n== Descriptive Statistics ==")
            print(df.describe(include="all"))

        print("\n")

    elif choice == "6":
        if df is None:
            print("Please load dataset first!")
        else:
            plt.close("all")

            print("\n== Data Visualization ==")
            print("1. Bar Plot")
            print("2. Line Plot")
            print("3. Scatter Plot")
            print("4. Pie Chart")
            print("5. Histogram")
            print("6. Stack Plot")
            print("7. Back")

            while True:
                ch = input("\nEnter your choice: ")

                if ch == "7":
                    break

                fig = None

                if ch in ["1", "2", "3"]:
                    x = input("Enter x-axis column: ").strip()
                    y = input("Enter y-axis column: ").strip()

                    if x in df.columns and y in df.columns:
                        if pd.api.types.is_numeric_dtype(df[y]):
                            if ch == "1":
                                ax = df.plot(x=x, y=y, kind="bar")
                            elif ch == "2":
                                ax = df.plot(x=x, y=y, kind="line")
                            else:
                                ax = df.plot(x=x, y=y, kind="scatter")
                            fig = ax.get_figure()
                        else:
                            print("Y-axis must contain numeric data!")
                    else:
                        print("Invalid column name!")

                elif ch == "4":
                    col = input("Enter category column: ").strip()
                    if col in df.columns:
                        ax = df[col].value_counts().plot(kind="pie", autopct="%1.1f%%")
                        ax.set_ylabel("")
                        fig = ax.get_figure()
                    else:
                        print("Column not found!")

                elif ch == "5":
                    col = input("Enter numeric column: ").strip()
                    if col in df.columns:
                        values = pd.to_numeric(df[col], errors="coerce").dropna()
                        if len(values) > 0:
                            ax = values.plot(kind="hist")
                            fig = ax.get_figure()
                        else:
                            print("No numeric data found!")
                    else:
                        print("Column not found!")

                elif ch == "6":
                    x = input("Enter category column: ").strip()
                    cols = input("Enter numeric columns separated by comma: ")
                    selected = [c.strip() for c in cols.split(",")]

                    if x in df.columns and selected and all(c in df.columns for c in selected):
                        if all(pd.api.types.is_numeric_dtype(df[c]) for c in selected):
                            ax = df.set_index(x)[selected].plot(kind="area", stacked=True)
                            fig = ax.get_figure()
                        else:
                            print("Select numeric columns only!")
                    else:
                        print("Invalid column name!")

                else:
                    print("Invalid choice!")

                if fig is not None:
                    fig.suptitle("Data Visualization")
                    fig.tight_layout()
                    plot = fig
                    plt.show()
                    print("Visualization displayed successfully!")


    elif choice == "7":
        if plot is None:
            print("Please create a plot first!")
        else:
            name = input("Enter file name (e.g. plot.png): ")
            if not name.lower().endswith(".png"):
                name += ".png"

            plot.savefig(name)
            print("Visualization saved successfully!")


    elif choice == "8":
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice!")
