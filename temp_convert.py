def Project_2_temp_converter():
    """Convert Celsius to Fahrenheit and vice versa"""
    print("=== Temperature Converter ===")
    print("1. Celsius to Fahrenheit")
    print("Fahrenheit to Celsius")

    choice = input("choose (1 or 2): ")
    temp = float(input("Enter Temperature:" ))

    if choice == "1":
        result = (temp * 9/5) + 32
        print(f"{temp}°C = {result}°F")
    else:
        result = (temp - 32) * 5/9 
        print(f"{temp}°F = {result}°C") 
Project_2_temp_converter()         