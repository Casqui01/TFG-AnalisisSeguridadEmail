from Modulos.MetodosAuxiliares import Fore, limpiar_pantalla, colored
from Modulos.AnalisisSPF import analizar_spf
from Modulos.AnalisisDMARC import analizar_dmarc
from Modulos.AnalisisDKIM import analizar_dkim_eml, analizar_dkim_exhaustivo, seleccionar_selectores_personalizados
from Modulos.AnalisisMX import analizar_mx
from Modulos.AnalisisSTARTTLS import analizar_starttls
from Modulos.GeneradorPDF import generar_pdf
from Modulos.GeneradorCSV import generar_csv
from Modulos.InterpretacionRegistros import interpretar_spf, interpretar_dmarc, interpretar_dkim


def realizar_analisis_completo():

    limpiar_pantalla()
    print(colored("============================================", Fore.CYAN))
    print(colored("=== ANÁLISIS COMPLETO DE SEGURIDAD EMAIL ===", Fore.CYAN))
    print(colored("============================================", Fore.CYAN) + "\n")
    
    puntuacion = 0
    
    # DOMINIOS: gmail.com, outlook.com, yahoo.com, proton.me, icloud.com, zohomail.eu
    dominio = input("Introduce un dominio: ").strip().lower()
    print()

    dominio = dominio.replace("https://", "")
    dominio = dominio.replace("http://", "")
    dominio = dominio.replace("www.", "")
    dominio = dominio.split("/")[0]


    # SPF
    print(colored("[ --- SPF --- ]", Fore.MAGENTA))

    spf = analizar_spf(dominio)

    if spf:
        print(colored("SPF encontrado:", Fore.GREEN))
        print(spf)
        print(colored("\nInterpretación:", Fore.YELLOW))
        interpretaciones_spf = interpretar_spf(spf)
        for interpretacion in interpretaciones_spf:
            print(f"  • {interpretacion}")
        puntuacion += 1
    else:
        print("No se encontró SPF")
    print()



    # DMARC
    print(colored("[ --- DMARC --- ]", Fore.MAGENTA))

    dmarc = analizar_dmarc(dominio)

    if dmarc:
        print(colored("DMARC encontrado:", Fore.GREEN))
        print(dmarc)
        print(colored("\nInterpretación:", Fore.YELLOW))
        interpretaciones_dmarc = interpretar_dmarc(dmarc)
        for interpretacion in interpretaciones_dmarc:
            print(f"  • {interpretacion}")
        puntuacion += 1
    else:
        print("No se encontró DMARC")
    print()



    # DKIM
    print(colored("[ --- DKIM --- ]", Fore.MAGENTA))

    print(colored("Elige modo DKIM:", Fore.CYAN))
    print("1. Exhaustivo (prueba todos los selectores predefinidos)")
    print("2. Selectivo (elige un conjunto de selectores predefinidos)")
    print("3. Desde .eml (buscar .eml en carpeta Correos y extraer selector)")
    modo_dkim = input(colored("Seleccione una opción: ", Fore.YELLOW)).strip()
    print()

    modo = ""
    dkim = None

    if modo_dkim == '1':
        dkim = analizar_dkim_exhaustivo(dominio)
        modo = 'exhaustivo'
    elif modo_dkim == '2':
        selectores = seleccionar_selectores_personalizados()
        if selectores:
            dkim = analizar_dkim_exhaustivo(dominio, selectores=selectores)
            modo = 'selectivo'
        else:
            print("No se seleccionaron selectores válidos; se usará modo exhaustivo.")
            dkim = analizar_dkim_exhaustivo(dominio)
            modo = 'exhaustivo'
    elif modo_dkim == '3':
        dkim = analizar_dkim_eml(dominio)
        modo = 'eml'
    else:
        print("Opción DKIM no válida, se usará modo exhaustivo por defecto.")
        dkim = analizar_dkim_exhaustivo(dominio)
        modo = 'exhaustivo'

    if dkim:
        print(colored("Registros DKIM encontrados:", Fore.GREEN))
        for key in dkim:
            print(f"Selector: {key.get('selector')}")
            print(f"Registro: {key.get('registro')}")
            print(colored("\nInterpretación:", Fore.YELLOW))
            interpretaciones_dkim = interpretar_dkim(key.get('registro'))
            for interpretacion in interpretaciones_dkim:
                print(f"  • {interpretacion}")
            print()
        puntuacion += 1
    else:
        print("No se encontraron registros DKIM utilizando los selectores evaluados.")
        print()



    # MX
    print(colored("[ --- MX --- ]", Fore.MAGENTA))

    mx = analizar_mx(dominio)

    if mx:
        print(colored("Registros MX encontrados:", Fore.GREEN))
        for servidor in mx:
            print(f"Prioridad: {servidor['prioridad']}")
            print(f"Servidor: {servidor['servidor']}\n")
        puntuacion += 1
    else:
        print("No se encontraron registros MX")
        print()



    # STARTTLS
    print(colored("[ --- STARTTLS --- ]", Fore.MAGENTA))

    tls, servidor = analizar_starttls(dominio)

    if tls:
        print(colored(f"Servidor principal: {servidor}", Fore.GREEN))
        print(colored("El servidor soporta STARTTLS", Fore.GREEN))
        puntuacion += 1
    else:
        if servidor:
            print(colored(f"Servidor principal: {servidor}", Fore.YELLOW))
        print(colored("El servidor NO soporta STARTTLS", Fore.RED))



    # PUNTUACIÓN FINAL
    print("\n=======================")
    print("=== RESULTADO FINAL ===")
    print("=======================\n")

    print(f"Puntuación: {puntuacion}/5")

    clasificacion = ""

    match puntuacion:
        case 5:
            print("-- Excelente: El dominio tiene una configuración de seguridad email completa.")
            clasificacion = "Excelente"
        case 4:
            print("-- Muy bueno: El dominio tiene la mayoría de las medidas de seguridad implementadas.")
            clasificacion = "Muy bueno"
        case 3:
            print("-- Regular: El dominio tiene algunas medidas de seguridad implementadas.")
            clasificacion = "Regular"
        case 2:
            print("-- Bajo: El dominio necesita mejorar su configuración de seguridad email.")
            clasificacion = "Bajo"
        case 1 | 0:
            print("-- Crítico: El dominio tiene graves problemas de seguridad email.")
            clasificacion = "Crítico"
        case _:
            print("-- ERROR")
    print("\n")



    # EXPORTAR RESULTADOS
    print("Elija el formato de exportación:")
    print("1. PDF")
    print("2. CSV")
    print("3. Ambos")
    print("4. No exportar")

    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
        generar_pdf(dominio, spf, dmarc, dkim, mx, tls, puntuacion, clasificacion, modo)
        print(f"Informe generado: Informe_{dominio}_{modo}.pdf")
    elif opcion == "2":
        generar_csv(dominio, spf, dmarc, dkim, mx, tls, puntuacion, clasificacion)
        print("Resultados exportados a historico_analisis.csv")
    elif opcion == "3":
        generar_pdf(dominio, spf, dmarc, dkim, mx, tls, puntuacion, clasificacion, modo)
        generar_csv(dominio, spf, dmarc, dkim, mx, tls, puntuacion, clasificacion)
        print("Resultados exportados")

    opcion = input("\nPresione Enter para volver al menú principal...")
