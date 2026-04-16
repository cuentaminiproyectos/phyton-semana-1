

name = input ("cual es tu nombre?")

name = name.capitalize()

peso = float (input("cuanto pesas?"))

altura = float (input("cuanto mides?"))

imc = peso / altura ** 2
print (f"hola {name}, tu IMC es %{imc:.2f}")

