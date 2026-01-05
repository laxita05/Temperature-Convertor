class TemperatureConverter:
    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        return (fahrenheit - 32) * 5 / 9
    
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9 / 5) + 32
    
    @staticmethod
    def get_temperature_input(prompt):
        while True:
            try:
                return float(input(f"Enter {prompt}: "))
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    
    @staticmethod
    def get_temperature_unit():
        while True:
            unit = input("Enter unit (C for Celsius, F for Fahrenheit): ").upper()
            if unit in ['C', 'F']:
                return unit
            print("Invalid unit. Please enter 'C' or 'F'.")
    
    @staticmethod
    def display_conversion_result(original_value, original_unit, converted_value, converted_unit):
        print(f"\nConversion Result:")
        print(f"{original_value:.2f}{original_unit} = {converted_value:.2f}{converted_unit}")
    
    @staticmethod
    def display_temperature_interpretation(celsius, is_original_celsius):
        interpretation = "Interpretation: "
        
        if celsius < 0:
            interpretation += "Freezing cold ❄️"
        elif celsius < 10:
            interpretation += "Very cold 🥶"
        elif celsius < 20:
            interpretation += "Cool 😊"
        elif celsius < 30:
            interpretation += "Room temperature/Comfortable 🌤️"
        elif celsius < 40:
            interpretation += "Warm ☀️"
        elif celsius < 60:
            interpretation += "Hot 🔥"
        else:
            interpretation += "Extremely hot! ♨️"
        
        print(interpretation)

def fahrenheit_to_celsius_menu():
    print("\n=== FAHRENHEIT TO CELSIUS ===")
    fahrenheit = TemperatureConverter.get_temperature_input("Fahrenheit")
    celsius = TemperatureConverter.fahrenheit_to_celsius(fahrenheit)
    TemperatureConverter.display_conversion_result(fahrenheit, "°F", celsius, "°C")
    TemperatureConverter.display_temperature_interpretation(celsius, False)

def celsius_to_fahrenheit_menu():
    print("\n=== CELSIUS TO FAHRENHEIT ===")
    celsius = TemperatureConverter.get_temperature_input("Celsius")
    fahrenheit = TemperatureConverter.celsius_to_fahrenheit(celsius)
    TemperatureConverter.display_conversion_result(celsius, "°C", fahrenheit, "°F")
    TemperatureConverter.display_temperature_interpretation(celsius, True)

def convert_multiple_temperatures():
    print("\n=== MULTIPLE TEMPERATURE CONVERSION ===")
    print("1. Convert multiple Fahrenheit to Celsius")
    print("2. Convert multiple Celsius to Fahrenheit")
    
    choice = input("Select conversion type (1-2): ")
    temperatures = []
    
    print("Enter temperatures (one per line). Press Enter on empty line to finish:")
    while True:
        temp_input = input("Temperature: ").strip()
        if not temp_input:
            break
        try:
            temperatures.append(float(temp_input))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    
    if not temperatures:
        print("No temperatures entered.")
        return
    
    print("\n=== CONVERSION RESULTS ===")
    print("Original\tConverted")
    
    if choice == '1':
        for temp in temperatures:
            converted = TemperatureConverter.fahrenheit_to_celsius(temp)
            print(f"{temp}°F\t\t{converted:.2f}°C")
    elif choice == '2':
        for temp in temperatures:
            converted = TemperatureConverter.celsius_to_fahrenheit(temp)
            print(f"{temp}°C\t\t{converted:.2f}°F")
    else:
        print("Invalid choice.")

def display_conversion_table():
    print("\n=== TEMPERATURE CONVERSION TABLE ===")
    print("Choose table type:")
    print("1. Fahrenheit to Celsius (-50°F to 150°F)")
    print("2. Celsius to Fahrenheit (-50°C to 100°C)")
    
    choice = input("Select option (1-2): ")
    print("\nTemperature\tConverted")
    print("-----------\t----------")
    
    if choice == '1':
        for f in range(-50, 151, 10):
            c = TemperatureConverter.fahrenheit_to_celsius(f)
            print(f"{f}°F\t\t{c:.2f}°C")
    elif choice == '2':
        for c in range(-50, 101, 10):
            f = TemperatureConverter.celsius_to_fahrenheit(c)
            print(f"{c}°C\t\t{f:.2f}°F")
    else:
        print("Invalid choice.")

def temperature_comparison():
    print("\n=== TEMPERATURE COMPARISON ===")
    print("Enter two temperatures to compare:")
    
    temp1 = TemperatureConverter.get_temperature_input("first temperature")
    unit1 = TemperatureConverter.get_temperature_unit()
    temp2 = TemperatureConverter.get_temperature_input("second temperature")
    unit2 = TemperatureConverter.get_temperature_unit()
    
    # Convert both to Celsius for comparison
    temp1_c = TemperatureConverter.fahrenheit_to_celsius(temp1) if unit1 == 'F' else temp1
    temp2_c = TemperatureConverter.fahrenheit_to_celsius(temp2) if unit2 == 'F' else temp2
    
    print("\n=== COMPARISON RESULTS ===")
    unit_symbol1 = "°F" if unit1 == 'F' else "°C"
    unit_symbol2 = "°F" if unit2 == 'F' else "°C"
    print(f"Temperature 1: {temp1}{unit_symbol1} = {temp1_c:.2f}°C")
    print(f"Temperature 2: {temp2}{unit_symbol2} = {temp2_c:.2f}°C")
    
    if abs(temp1_c - temp2_c) < 0.01:
        print("Both temperatures are EQUAL.")
    elif temp1_c > temp2_c:
        difference = temp1_c - temp2_c
        print(f"Temperature 1 is {difference:.2f}°C WARMER than Temperature 2.")
    else:
        difference = temp2_c - temp1_c
        print(f"Temperature 1 is {difference:.2f}°C COOLER than Temperature 2.")

def main():
    print("=== TEMPERATURE CONVERTER ===")
    
    while True:
        print("\n=== MAIN MENU ===")
        print("1. Convert Fahrenheit to Celsius")
        print("2. Convert Celsius to Fahrenheit")
        print("3. Convert Multiple Temperatures")
        print("4. View Conversion Table")
        print("5. Temperature Comparison")
        print("6. Exit")
        
        choice = input("Select an option (1-6): ")
        
        if choice == '1':
            fahrenheit_to_celsius_menu()
        elif choice == '2':
            celsius_to_fahrenheit_menu()
        elif choice == '3':
            convert_multiple_temperatures()
        elif choice == '4':
            display_conversion_table()
        elif choice == '5':
            temperature_comparison()
        elif choice == '6':
            print("Thank you for using Temperature Converter. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

# Test function
def run_tests():
    print("=== TEMPERATURE CONVERTER TESTS ===\n")
    
    # Test known conversion values
    test_cases = [
        (32, 0, "Fahrenheit to Celsius"),
        (212, 100, "Fahrenheit to Celsius"),
        (0, 32, "Celsius to Fahrenheit"),
        (100, 212, "Celsius to Fahrenheit"),
        (-40, -40, "Fahrenheit to Celsius")
    ]
    
    for input_temp, expected, test_name in test_cases:
        if "Fahrenheit" in test_name:
            result = TemperatureConverter.fahrenheit_to_celsius(input_temp)
        else:
            result = TemperatureConverter.celsius_to_fahrenheit(input_temp)
        
        passed = abs(result - expected) < 0.01
        status = "PASS" if passed else "FAIL"
        print(f"{status}: {test_name}")
        print(f"  Input: {input_temp} → Expected: {expected}, Got: {result:.2f}")

if __name__ == "__main__":
    # Uncomment the line below to run tests
    # run_tests()
    main()