def main():
    print("PRECIO DE UNA COMPRA CON IVA DEL 16%")
    z = "S"
    while(z=="S"):
        try:
            #Entrada de Datos
            monto = float(input("Monto de la compra en US$: "))
        except ValueError:
            print("¡ERROR! Monto inválido")
        else:
            #Procesamiento de Datos
            iva = 0.16
            total = monto*(iva + 1)
            #Salida de Datos
            print("\nMonto:",round(monto,2),"US$")
            print("IVA:  ",str(iva*100)+"%")
            print("-"*100)
            print("TOTAL:",round(total,2),"US$")
            print("\n¿Quiere calcular el Total a Pagar de otra compra (S/N)?")
            z = ""
            while(z!="S") and(z!="N"):
                z = input()
                z = z.upper()
main()