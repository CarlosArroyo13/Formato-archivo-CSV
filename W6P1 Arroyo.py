
# Se inicializan variables de archivo original y el nuevo archivo
originalFile = r"C:\Users\charl\OneDrive\Documentos\Tiffin University\16.Fundamentos de la programación\Semana 6\Formato-archivo-CSV\ventas.txt"
newFile = r"C:\Users\charl\OneDrive\Documentos\Tiffin University\16.Fundamentos de la programación\Semana 6\Formato-archivo-CSV\ganancias.txt"

# función para obtener el contenido del archivo original y dar formato en la impresión
def getFile(readFile):

    # Se declaran variables para obtener nuevos valores
    quantities = []
    flavors = []
    arrayPrices = []
    milkshakePrice = 1.99

    # Se declaran variables de encabezados de tabla
    headerFlavor = "Sabor del helado"
    headerPrice = "Ventas mensuales"

    # Se obtiene el contenido del archivo aceptando todos sus caracteres y para solo lectura
    with open(readFile, "r", encoding="utf-8") as content:
        # Se obtiene un array de los valores contenidos en el archivo
        text = content.readlines()

    # Se realiza un bucle para evaluar cada elemento y separar según su valor
    for el in text:
        el = el.strip()
        try:
            float(el)
            el = int(el)
            # Se obtiene un array de las cantidades
            quantities.append(el)
        except ValueError:
            # Se obtiene un array de los sabores
            flavors.append(el)

    # Se imprime encabezados
    output = f"{headerFlavor:<25}{headerPrice:>7}"
    output += "\n" + "=" * 45 

    # Se imprimen valores con formato y calculos de venta
    for flavor, quantity in zip(flavors, quantities):
        milkshakeSale = quantity * milkshakePrice
        arrayPrices.append(round(milkshakeSale, 2))
        output += f"\n{flavor:<25}{'$':>10}{milkshakeSale:>7.2f}"

    # Se obtienen valores de función
    return output, arrayPrices, flavors, quantities

# Se realiza función para obtener los calculos finales
def getData(arrayPrices, flavors, quantities):
    valueMax = max(arrayPrices)
    priceIndexMax = arrayPrices.index(valueMax)
    flavorIndexMax = flavors[priceIndexMax]
    valueMin = min(arrayPrices)
    priceIndexMin = arrayPrices.index(valueMin)
    flavorIndexMin = flavors[priceIndexMin]
    quantityTotal = sum(quantities)
    saleTotal = sum(arrayPrices)
    
    # Se imprimen valores de dichos calculos.
    output = f"\nEl sabor de {flavorIndexMax} tuvo las ventas más altas de este mes con un total de ${valueMax}"
    output += f"\nEl sabor de {flavorIndexMin} tuvo las ventas más bajas de este mes con un total de ${valueMin}"
    output += f"\nEl número total de batidos vendidos fue de: {quantityTotal}"
    output += f"\nEl número total de ventas fue de: ${saleTotal}"
    output += f"\nEl número total de ventas en promedio para cada batido fue de: ${saleTotal/(len(flavors)):.2f}"
    output += f"\nEl número total de batidos fue de: {len(flavors)}"

    # Se retorna valor de salida
    return output


# Se efectua función para crear un nuevo archivo y sobreescibir el nuevo contenido
def getNewFile(writeFile, content, data):
    with open(writeFile, "w", encoding="utf-8") as f:
        f.write(content)
        f.write(data)

# Se efectua función main() para ejecutar las funciones anteriores
def main():
    contentFile, arrayPrices, flavors, quantities = getFile(originalFile)
    datas = getData(arrayPrices, flavors, quantities)
    getNewFile(newFile, contentFile, datas)
    print(contentFile)
    print(datas)

# Se ejecuta el programa entero
main()

    

