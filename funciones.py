#función sin parámetros ni retorno
def saludar_usuario():
    print("¡Hola,: Bienvenido al programa!")
saludar_usuario()

#función con parámetros pero sin retorno
def saludar_usuario(nombre):
    print(f"¡Hola, {nombre}: Bienvenido al programa!")
saludar_usuario("reinaldo")    

#función con parametro y retorno
def calcular_iva(venta):
    return venta*0.19
print(calcular_iva(10000))

#programa que calcula el valor del iva 
def calcular_iva():
    subtotal = float(input("Ingrese el subtotal "))
    iva = subtotal*0.19
    return iva
print(f" el iva es {calcular_iva()}")

#Calcular ventas con parametros y retorno
def calcular_total(sub_total , IVA=0.19):
    total = sub_total*IVA
    return total+sub_total
sub_total = float(input(" ingrese el subtotal "))
print(f" el total a pagar es {calcular_total(sub_total)} ")

#función que recibe tres números y devuelve la suma de ellos. 
def suma(a , b):
    print(a+b)
suma(6 , 4)   

#Desarrollar una función que reciba tres números ingresados por el cliente y devuelva la suma de ellos.
def suma_cliente():
    num1 = float(input("ingrese el primer numero " ))
    num2 = float(input("ingrese el segundo numero " ))
    num3 = float(input("ingrese el tercer numero " ))
    total = num1+num2+num3
    return total
print(suma_cliente())       

#Desarrollar una función en Python que recibe los gastos de pasajes de los 6 días de la semana y calcular el total gastado. 
def gastos_pasaje(glunes,gmartes,gmiercoles,gjueves,gviernes,gsabado):
    total_g = glunes+gmartes+gmiercoles+gjueves+gviernes+gsabado
    return total_g
print(gastos_pasaje(3400,6800,3400,6800,3400,6800)) 

#Crear una función que toma el precio unitario, la cantidad vendida y devuelve el total de la venta.
def venta(precio_u,cantidad_V):
    total_venta = precio_u*cantidad_V
    return total_venta
print(f" total de la venta es {venta(precio_u=50000 , cantidad_V=4)}")

#Crear una función que tome el costo unitario, el precio de venta y devuelve la ganancia obtenida.
def ganancia(costo_U,precio_venta):
    total_ganancia = precio_venta-costo_U
    return total_ganancia
print(f"total de ganancias es {ganancia(costo_U=15000 , precio_venta=20000)}")



#Crear una función que tome el precio original y el porcentaje de descuento y devuelve el precio con descuento.
def precio(precio_original,descuento=0.19):
    P_descuento = precio_original*descuento
    return precio_original-P_descuento
print(f"el precio con descuento es {precio(precio_original=45000)}")    

#Desarrolle una función que calcule el saldo final del inventario teniendo en cuenta esta recibe 4 parámetros y que saldo final inventario= Saldo inicialmes + cantidadesCompradas- cantidades vendidas y cantDadaDeBaja.
def calcular_saldo_final(saldo_inicial, cant_compradas, cant_vendidas, cant_dada_baja):
    saldo_final = saldo_inicial + cant_compradas - cant_vendidas - cant_dada_baja
    return saldo_final
saldo_inicial = 500     
cant_compradas = 200     
cant_vendidas = 300      
cant_dada_baja = 20      
saldo_final = calcular_saldo_final(saldo_inicial, cant_compradas, cant_vendidas, cant_dada_baja)


print(f" El saldo final del inventario es {saldo_final}")

#llamar un mensaje cada que se requiera
def llamada(mensaje):
    print("cordial saludo")
    print("bienvenido")
    print(mensaje)
opcion = int(input("ingrese una opcion...entre 1 y 3: "))
if opcion==1:
    llamada("elegiste la opcion 1")
elif opcion==2:
    llamada("elegiste la opcion 2")
elif opcion==3:
    llamada("elegiste la opcion 3")
else:
    print("la opcion no es correcta")        

#decir si alguien es alto, dependiendo de la altura
def calcularAltura():
    altura = int(input("ingresa tu altura en metros : "))

    if altura>=190:
        print("eres alto")
    else:
        print("eres bajito")

calcularAltura()    

    





    




