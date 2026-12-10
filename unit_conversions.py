#gravity in m/s^2
moon_g=1.62
earth_g=9.81
mercury_g=3.70
venus_g=8.87
mars_g=3.72

#temp input
#C=float(input("Degrees Celsius: "))
#F=float(input("Degrees Fahrenheit: "))

#unit conversions
lbf=4.4482216 #converts lbf to newtons
newtons=0.224809 #converts newtons to lbf
kg=0.10197 #newtons on earth to kg
slug=14.5939029 #kg to slug


operation = input(
    "Choose temperature (T), planet weight (P), or unit conversion (U): "
).strip().lower()

if operation == "t":
    choice = input(
        "Choose Celsius to Fahrenheit (C), Fahrenheit to Celsius (F), Fahrenheit to Rankine (R) or Celsius to Kelvin (K)? "
    ).strip().lower()

    if choice == "c":
        celsius = float(input("Degrees Celsius: "))
        cel = (celsius*9/5)+32
        print("Celsius:", round(cel, 2))
    elif choice == "f":
        fahrenheit = float(input("Degrees Fahrenheit: "))
        c = (fahrenheit - 32)*(5/9)
        print("Degrees Celsuis:", round(c, 2))
    elif choice == "r":
        rankine = float(input("Degrees Fahrenheit: "))
        print("Rankine:", round((rankine + 460.67), 2))    
    elif choice == "k":
        kelvin = float(input("Degrees Celsius: "))
        kel = kelvin + 274.15
        print("Kelvin:", round(kel, 2))
    else:
        raise ValueError("Please choose C, F, R, or K.")
elif operation == "p":
    weight = float(input("Weight on Earth in newtons: "))
    print(f"Earth: {weight} N")
    for planet, gravity in (
        ("Moon", moon_g),
        ("Mercury", mercury_g),
        ("Venus", venus_g),
        ("Mars", mars_g),
    ):
        print(f"{planet}: {weight * gravity / earth_g} N")
elif operation == "u":
    print(
        "Conversions: 1) lbf to N  2) N to lbf  3) Earth weight in N to kg"
        "  4) Earth weight in N to slugs  5) kg to slugs  6) slugs to kg"
    )
    conversion = input("Choose a conversion (1-6): ").strip()
    value = float(input("Value to convert: "))

    if conversion == "1":
        print(f"{value} lbf = {value * lbf} N")
    elif conversion == "2":
        print(f"{value} N = {value * newtons} lbf")
    elif conversion == "3":
        print(f"{value} N = {value * kg} kg")
    elif conversion == "4":
        print(f"{value} N = {value * kg / slug} slugs")
    elif conversion == "5":
        print(f"{value} kg = {value / slug} slugs")
    elif conversion == "6":
        print(f"{value} slugs = {value * slug} kg")
    else:
        raise ValueError("Please choose a conversion from 1 to 6.")
else:
    raise ValueError("Please choose T, P, or U.")
