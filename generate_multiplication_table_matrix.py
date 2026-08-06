def multiplication_table():
    print("Multiplication Table (1 to 10):\n")
    # Print header row 
    header = "     " + "".join([f"{i:4}" for i in range(1, 11)])
    print(header)
    print("  " + "-" * 45)

    for i in range(1, 11):
        row = f"{i:2} |"
        for j in range(1, 11):
            row += f"{i * j:4}"
        print(row)

# Run the table generator
multiplication_table()
