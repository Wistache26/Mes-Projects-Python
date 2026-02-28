def project_22_currency_converter():
    """Convert between different currencies"""
    # Exchange rates (relative to USD)
    rates = {
        "USD": 1.0,
        "EUR": 0.85,
        "GBP": 0.73,
        "JPY": 110.0,
        "CAD": 1.25,
        "AUD": 1.35
    }

    print("=== Currency Converter ===")
    print("Available currencies:", ", ".join(rates.keys()))

    from_currency = input("\nFrom currency: ").upper()
    to_currency = input("To currency: ").upper()
    amount = float(input("Amount: "))

    if from_currency in rates and to_currency in rates:
        #Convert to USD  first, then to target currency
        usd_amount = amount / rates[from_currency]
        converted = usd_amount * rates[to_currency]
        print(f"\n{amount} {from_currency} = {converted:.2f} {to_currency}")
    else:
        print("Invalid currency!")
project_22_currency_converter()