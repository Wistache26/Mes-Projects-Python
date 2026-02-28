def Project_6_multiplication_table():
    """Generate multiplication table for any number"""
    print("=== Multiplication Table Generator ===")
    num = int(input("Enter a number: "))
    
    print(f"\nMuliplication table for {num}:")
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
Project_6_multiplication_table()