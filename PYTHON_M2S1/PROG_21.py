#PROGRAMA 21
#Sandra Denis Almejo Contreras
#Superficie y volumen de un cilindro
#La formula para la superficie es: (2)(pi)(r)(r+h)
#La formula para el volumen es:(pi)(r2)(h)
radio=float(input("Proporciona medida del radio"))
altura=float(input("Proporciona medida de altura"))
suma=radio+altura
elev=radio**2
superficie=2*3.1416*radio*suma
volumen=3.1416*elev*altura
print("La superficie del cilindro es",superficie)
print("El volumen del cilindro es",volumen)
print("FIN DEL PROGRAMA")