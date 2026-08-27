def celsius_to_fahrenheit(celsius):
    return (celsius * 9)
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit *5)
print("Temperature converter")
print("1. celsius to fahrenheit")
print("2. fahrenheit to celsius")
choice = int(input("enter your choice:"))
if choice == 1:
 celsius = float(input("enter temperature in celsius:"))
 result = celsius_to_fahrenheit(celsius)
 print("temperature in fahrenheit:",result)
elif choice==2:
 fahrenheit = float(input("enter temperature in fahrenheit:"))
 result = fahrenheit_to_celsius(fahrenheit)
 print("temperature in celsius:",result)
else:
   print("invalid choice")