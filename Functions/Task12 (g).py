def celsius_fahrenheit(celsius) :
    return (celsius * 9/5) + 32

# Demonstrate
test_celsius = 25
test_fahrenheit = celsius_fahrenheit(test_celsius)
print(f"{test_celsius}°C is equivalent to {test_fahrenheit}°F")