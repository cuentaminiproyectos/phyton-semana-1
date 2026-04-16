

año_actual = 2026

año_de_nacimiento = int(input("cual es tu año de nacimiento?"))

edad = año_actual - año_de_nacimiento

print(f"tu edad es {edad} años")

par_o_impar = edad % 2
if par_o_impar == 0:
    print("tu edad es par")
else:   
     print("tu edad es impar")