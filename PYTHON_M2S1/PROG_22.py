#PROGRAMA 22
#Sandra Denis Almejo Contreras
#Venta de un restaurante
cantham=int(input("¿Cuantas hamburguesas se consumieron?"))
pham=float(input("Inserta el precio de la hamburguesa"))
tham=cantham*pham
cantref=int(input("¿Cuantos refrescos se consumieron?"))
pref=float(input("Inserta el precio de el refresco"))
tref=cantref*pref
cantce=int(input("¿Cuantas cervezas se consumieron?"))
pce=float(input("Inserta el precio de la cerveza"))
tce=cantce*pce
canten=int(input("¿Cuantas ensaladas se consumieron?"))
pen=float(input("Inserta el precio de la ensalada"))
ten=canten*pen
cantpo=int(input("¿Cuantos postres se consumeron?"))
ppos=float(input("Inserta el precio del postre"))
tpos=cantpo*ppos
suma=tham+tref+tce+ten+tpos
print("El total a pagar por toda la comida es",suma)
print("FIN DEL PROGRAMA")