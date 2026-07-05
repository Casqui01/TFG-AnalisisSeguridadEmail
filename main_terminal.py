from Modulos.GestionSelectoresDKIM import gestionar_selectores_dkim
from Modulos.AnalisisCompleto import realizar_analisis_completo
from Modulos.MetodosAuxiliares import Fore, limpiar_pantalla, colored


if __name__ == "__main__":
    while True:
        limpiar_pantalla()

        print(colored("=====================================", Fore.CYAN))
        print(colored("=== ANALIZADOR DE SEGURIDAD EMAIL ===", Fore.CYAN))
        print(colored("=====================================\n", Fore.CYAN))

        print("Elige qué quiere hacer:")
        print("1. Análisis completo (SPF, DMARC, DKIM, MX, STARTTLS)")
        print("2. Gestión de selectores DKIM (añadir, eliminar, listar)")
        print("3. Salir")
        opcion = input(colored("Seleccione una opción: ", Fore.YELLOW)).strip()
        print()

        if opcion == "1":
            realizar_analisis_completo()
        elif opcion == "2":
            gestionar_selectores_dkim()
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción no válida. Inténtelo de nuevo.")
            input("Presione Enter para continuar...")
