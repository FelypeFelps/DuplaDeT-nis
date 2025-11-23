def celsius_para_fahrenheit(celsius):
    fahrenheit = celsius * 1.8 + 32
    return fahrenheit

temp_c = float(input("Digite a temperatura em Celsius: "))
temp_f = celsius_para_fahrenheit(temp_c)
print("A temperatura em Fahrenheit é:", temp_f)