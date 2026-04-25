import pandas as pd
from datetime import datetime

class CalculoVentas:
    def __init__(self, ruta_archivo):
        self.ruta = ruta_archivo
        self.df = None
        self.ingresobruto = 0
        self.comisionTotal= 0
        self.costrans = 0
        self.costmer = 0
        self.Ganancia = 0
        self.fecha = datetime.now().strftime("%d-%m-%Y")

    def LeerArchivo(self):
        try:
            self.df = pd.read_excel(self.ruta)
            print("Datos Cargados.")
            return True
        except FileNotFoundError:
            print("Error. El archivo no existe.")
            return False

    def CalcularIngreso(self):
        if self.df is None:
            self.LeerArchivo()
        else:
            self.ingresobruto = (self.df['Cantidad'] * self.df['Precio_Unitario']).sum()

    def CalcularCostmer(self):
        if self.df is None:
            self.LeerArchivo()
        else:
            self.costmer = (self.df['Cantidad'] * self.df['Costo_Unitario']).sum()

    def comision(self):    
        if self.df is None:
            self.LeerArchivo()
        else:
            filtro = (self.df['Metodo_Pago'] == "Tarjeta de Crédito") | (self.df['Metodo_Pago'] == "Punto de Venta")
            cb = self.df[filtro]
            comision = (cb['Cantidad'] * cb['Precio_Unitario']) * 0.05
            self.comisionTotal = comision.sum()

    def CostoTrans(self):
        if self.df is None:
            self.LeerArchivo()
        else:
            comision = self.df['Cantidad'] * 0.15
            self.costrans = comision.sum()

    def CalcGanancia(self):
        if self.df is None:
            self.LeerArchivo()
        else:
            self.CalcularIngreso()
            self.CalcularCostmer()
            self.comision()
            self.CostoTrans()
            self.Ganancia = self.ingresobruto - (self.comisionTotal + self.costmer + self.costrans)

    def Atributos(self):
        print(f"Ingreso Bruto: ${self.ingresobruto:.2f}")
        print(f"Costo de Mercancia: ${self.costmer:.2f}")
        print(f"Comision Bancaria: ${self.comisionTotal:.2f}")
        print(f"Costos de Transporte: ${self.costrans:.2f}")
        print(f"Ganancia Neta: ${self.Ganancia:.2f}")

    def CrearArchivo(self, name):
        if name == "":
            with open(f"Registro_{self.fecha}.txt", "w", encoding= "utf-8") as archivo:
                archivo.write("-" * 50 + "\n")
                archivo.write("                REGISTRO VENTAS                   \n")
                archivo.write("-" * 50 + "\n\n\n")
                archivo.write(f"Ingreso Bruto: ${self.ingresobruto:.2f}\n")
                archivo.write(f"Costo de Mercancia: ${self.costmer:.2f}\n")
                archivo.write(f"Comision Bancaria: ${self.comisionTotal:.2f}\n")
                archivo.write(f"Costos de Transporte: ${self.costrans:.2f}\n")
                archivo.write(f"Ganancia Neta: ${self.Ganancia:.2f}\n")
                archivo.write(f"Fecha: {self.fecha}\n\n\n")
                archivo.write("=" * 50)
        else:
            with open(f"{name}.txt", "w", encoding= "utf-8") as archivo:
                archivo.write("-" * 50 + "\n")
                archivo.write("                REGISTRO VENTAS                   \n")
                archivo.write("-" * 50 + "\n\n\n")
                archivo.write(f"Ingreso Bruto: ${self.ingresobruto:.2f}\n")
                archivo.write(f"Costo de Mercancia: ${self.costmer:.2f}\n")
                archivo.write(f"Comision Bancaria: ${self.comisionTotal:.2f}\n")
                archivo.write(f"Costos de Transporte: ${self.costrans:.2f}\n")
                archivo.write(f"Ganancia Neta: ${self.Ganancia:.2f}\n")
                archivo.write(f"Fecha: {self.fecha}\n\n\n")
                archivo.write("=" * 50)
        print("Archivo Creado exitosamente :)")