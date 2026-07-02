# VERSIÓN GUI CON CUSTOMTKINTER
# Descomenta la línea de abajo para usar la interfaz gráfica
from app_gui import main

# Para usar la versión terminal, comenta la línea anterior y descomenta lo siguiente:
# from Modulos.GestionSelectoresDKIM import gestionar_selectores_dkim
# from Modulos.AnalisisCompleto import realizar_analisis_completo
# from Modulos.MetodosAuxiliares import Fore, limpiar_pantalla, colored

# if __name__ == "__main__":
#     while True:
#         limpiar_pantalla()
#
#         # MENÚ PRINCIPAL
#
#         print(colored("=====================================", Fore.CYAN))
#         print(colored("=== ANALIZADOR DE SEGURIDAD EMAIL ===", Fore.CYAN))
#         print(colored("=====================================", Fore.CYAN) + "\n")
#
#         print("Elige que quiere hacer:")
#         print("1. Análisis completo (SPF, DMARC, DKIM, MX, STARTTLS)")
#         print("2. Gestión de selectores DKIM (añadir, eliminar, listar)")
#         print("3. Salir")
#         opcion = input(colored("Seleccione una opción: ", Fore.YELLOW)).strip()
#         print()
#
#         if opcion == "1":
#             realizar_analisis_completo()
#         elif opcion == "2":
#             gestionar_selectores_dkim()
#         elif opcion == "3":
#             print("Saliendo...")
#             exit()

if __name__ == "__main__":
    main()