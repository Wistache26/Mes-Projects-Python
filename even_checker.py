def Project_7_even_odd_checker():
    """Check if numbers are even or odd"""
    print("=== Even/Odd Chercker ===")
    numbers = input("Enter numbers separated by spaces: ").split()
    for num in numbers:
        n = int(num)
        if n % 2 == 0:
            print(f"{n} is Even")
        else:
            print(f"{n} is Odd")
Project_7_even_odd_checker()
