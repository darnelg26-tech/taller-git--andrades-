def cajero_automatico():
    print("--- BIENVENIDO AL CAJERO CARMEN A ---")
    
    # TIPO DE MONEDA
    print("\nTipos de monedas: \n1. BOLIVARES BS \n2. DOLARES $")
    tipo_moneda = int(input("Seleccione el tipo de moneda (1 o 2): "))

    # Asignamos el nombre de la moneda para que el recibo se vea bien
    simbolo_moneda = "BS" if tipo_moneda == 1 else "$"
        
    # TIPO DE CUENTA
    while True:
        print("\nTipos de cuenta: \n1. Ahorros \n2. Corriente")
        tipo_cuenta = input("Seleccione el tipo de cuenta (1 o 2): ")

        if tipo_cuenta in ["1", "2"]:
            break
        else:
            print("Seleccion invalida, por favor marque 1 ahorro o 2 corriente.")
            
    # MONTO A RETIRAR
    Monto_retirar = float(input("cuanto dinero vas a retirar: "))

    # Cálculo de Comisión (Solo para Cuenta Corriente)
    comision = 0
    if tipo_cuenta == "2":
        comision = Monto_retirar * 0.05  # Aplicamos un 5% de comisión
        print(f"Nota: Comisión de {comision} {simbolo_moneda} por uso de cuenta corriente.")
    
    total_a_debitar = Monto_retirar + comision

    # Seguridad
    if Monto_retirar % 10 != 0:
        print ("error: no compatible con denominacion disponible")
        return
    else:
        limite_excedido = False
        
        if tipo_moneda == 2 and Monto_retirar > 500:
            limite_excedido = True
        elif tipo_moneda == 1 and Monto_retirar > 10000:
            limite_excedido = True
        
        if limite_excedido:
            print("transaccion denegada: Excede limite Diario")
            return
                 
    # Desglose de los billetes 
    print("\nCalculando entrega de efectivo...")
    billetes_disponibles = [100, 50, 20, 10]
    cant_100 = Monto_retirar // 100
    resto = Monto_retirar % 100
    cant_50 = resto // 50
    resto = resto % 50
    cant_20 = resto // 20
    resto = resto % 20
    cant_10 = resto // 10
    print(f"cantidad_billetes: 100:{cant_100}, 50:{cant_50}, 20:{cant_20}, 10:{cant_10}")

       
    # Generación de Factura
    print("\n" + "="*30)
    print("       COMPROBANTE DE RETIRO")
    print("="*30)
    print(f"Tipo de Cuenta: {'Ahorros' if tipo_cuenta == '1' else 'Corriente'}")
    print(f"Moneda:         {simbolo_moneda}")
    print(f"Monto Retirado: {Monto_retirar} {simbolo_moneda}")
    print(f"Comisión:       {comision} {simbolo_moneda}")
    print(f"Total Debitado: {total_a_debitar} {simbolo_moneda}")
    print("-" * 30)
    print("desglose de billetes entregados:")
    # para que no imprima el decimal utilizo (int)
    if cant_100 > 0: print(f" - {int(cant_100)} billete(s) de 100 {simbolo_moneda}")
    if cant_50 > 0:  print(f" - {int(cant_50)} billete(s) de 50 {simbolo_moneda}")
    if cant_20 > 0:  print(f" - {int(cant_20)} billete(s) de 20 {simbolo_moneda}")
    if cant_10 > 0:  print(f" - {int(cant_10)} billete(s) de 10 {simbolo_moneda}")
    print("="*30)
    print("Gracias por usar nuestros servicios. ")
                 

# Ejecutar el programa
cajero_automatico()