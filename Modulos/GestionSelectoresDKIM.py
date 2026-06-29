import json
import os
from Modulos.MetodosAuxiliares import Fore, limpiar_pantalla, colored

#Carga los selectores desde el archivo JSON
def cargar_selectores():

    ruta_json = os.path.join(os.path.dirname(__file__), 'selectores_dkim.json')
    try:
        with open(ruta_json, 'r', encoding='utf-8') as archivo:
            datos = json.load(archivo)
            return datos['selectores']
    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        print("Error al cargar el archivo de selectores.")
        return []



#Guarda los selectores en el archivo JSON
def guardar_selectores(selectores):
    
    ruta_json = os.path.join(os.path.dirname(__file__), 'selectores_dkim.json')
    try:
        datos = {'selectores': selectores}
        with open(ruta_json, 'w', encoding='utf-8') as archivo:
            json.dump(datos, archivo, indent=2, ensure_ascii=False)
        print("Selectores guardados correctamente.")
        return True
    except Exception as e:
        print(f"Error al guardar los selectores: {e}")
        return False



#Añade un nuevo selector a la lista
def listar_selectores(selectores):
    
    print("\n[ --- SELECTORES DKIM ACTUALES --- ]\n")
    if not selectores:
        print("No hay selectores registrados.")
    else:
        for i, selector in enumerate(selectores, 1):
            print(f"{i}. {selector}")
    print()



#Añade un nuevo selector a la lista
def anadir_selector(selectores):
    
    nuevo_selector = input("\nIntroduce el nuevo selector: ").strip().lower()
    
    if not nuevo_selector:
        print("El selector no puede estar vacío.")
        return selectores
    
    if nuevo_selector in selectores:
        print(f"El selector '{nuevo_selector}' ya existe.")
        return selectores
    
    selectores.append(nuevo_selector)
    print(f"Selector '{nuevo_selector}' añadido correctamente.")
    return selectores


#Elimina un selector de la lista
def eliminar_selector(selectores):
    
    listar_selectores(selectores)
    
    try:
        indice = int(input("Introduce el número del selector a eliminar: "))
        
        if 1 <= indice <= len(selectores):
            selector_eliminado = selectores.pop(indice - 1)
            print(f"Selector '{selector_eliminado}' eliminado correctamente.")
        else:
            print("Número de selector inválido.")
    except ValueError:
        print("Por favor, introduce un número válido.")
    
    return selectores


#Menú principal para gestionar selectores DKIM
def gestionar_selectores_dkim():
    
    selectores = cargar_selectores()
    
    while True:
        limpiar_pantalla()
        print(colored("=====================================", Fore.CYAN))
        print(colored("=== GESTIÓN DE SELECTORES DKIM ===", Fore.CYAN))
        print(colored("=====================================\n", Fore.CYAN))
        
        print(colored("Elige una opción:", Fore.CYAN))
        print(colored("1. Listar selectores", Fore.YELLOW))
        print(colored("2. Añadir selector", Fore.YELLOW))
        print(colored("3. Eliminar selector", Fore.YELLOW))
        print(colored("4. Volver al menú principal", Fore.YELLOW))
        
        opcion = input(colored("\nSeleccione una opción: ", Fore.GREEN)).strip()
        
        if opcion == "1":
            listar_selectores(selectores)
        
        elif opcion == "2":
            selectores = anadir_selector(selectores)
            if guardar_selectores(selectores):
                pass 
        
        elif opcion == "3":
            if selectores:
                selectores = eliminar_selector(selectores)
                if guardar_selectores(selectores):
                    pass 
            else:
                print("No hay selectores para eliminar.")
        
        elif opcion == "4":
            print("\nVolviendo al menú principal...\n")
            break
        
        else:
            print("Opción no válida. Por favor, intenta de nuevo.")

        opcion = input("\nPresione Enter para volver al menú...")
