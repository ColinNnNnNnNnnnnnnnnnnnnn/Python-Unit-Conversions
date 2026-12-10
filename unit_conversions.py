#gravity in m/s^2
moon_g=1.62
earth_g=9.81
mercury_g=3.70
venus_g=8.87
mars_g=3.72

#temp input
C=20
F=95

#unit conversions
lbf=4.4482216 #converts lbf to newtons
newtons=0.224809 #converts newtons to lbf
kg=0.10197 #newtons on earth to kg
slug=14.5939029 #kg to slug

#temp conversions
def Fahrenheit():
    f_out=(C*(9/5))+32
    print(f_out)
def Celsius():
    c_out=(F-32)*(5/9)
    print (c_out)
    
#weight in newtons on earth
weight=690

#conversions
moon_weight=weight*moon_g/earth_g
mars_weight=weight*mars_g/earth_g
venus_weight=weight*venus_g/earth_g
mercury_weight=weight*mercury_g/earth_g
mass_kg=weight*kg
mass_slug=mass_kg*slug

#commands
