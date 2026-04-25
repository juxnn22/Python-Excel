import calculoventas as cv
from datetime import datetime

c = True
fecha = datetime.now().strftime(" %d/%m/%Y")
cont = 1
while c:
    print("    ANALISIS DE VENTAS ")
    print("\n==============================\n")
    print(f"\n\n Ejecución: #{cont}")
    print(f"fecha actual: {fecha} \n")
    r = input("\n Desea Calcular sus Ventas? (s/n): ")
    cont = cont + 1
    if r == "s":
        valido = False
        while not valido:
            ruta = input("\n Ingrese el nombre o la ruta del archivo: ")
            analisis = cv.CalculoVentas(ruta)
            valido = analisis.LeerArchivo()
        analisis.CalcGanancia()
        analisis.Atributos()
        g = input("\n Desea generar un .txt con un reporte? (s/n): ")
        if g == "s":
            nombre = input("Ingrese el nombre del archivo (presione enter para generar nombre automático con la fecha actual): ")
            #if nombre == "\n":
                #nombre = ""
            analisis.CrearArchivo(nombre)
    elif r == "n":
        c = False
        print("Saliendo del programa.")
    else:
        print("Respuesta incorrecta.")