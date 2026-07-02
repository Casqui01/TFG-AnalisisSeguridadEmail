import dns.resolver
from email import policy
from email.parser import BytesParser
import os
from Modulos.GestionSelectoresDKIM import cargar_selectores, guardar_selectores

def analizar_dkim_exhaustivo(dominio, selectores=None):

    # Configurar DNS
    resolver = dns.resolver.Resolver()
    resolver.nameservers = ['8.8.8.8']
    resolver.lifetime = 10

    # Cargar selectores desde JSON si no se proporcionan
    if selectores is None:
        selectores = cargar_selectores()
    if not selectores:
        print("No se encontraron selectores predefinidos.")
        return None

    encontrados = []

    try:
        for selector in selectores:
            # Construir dominio DKIM
            dkim_dominio = f"{selector}._domainkey.{dominio}"

            try:
                registros = resolver.resolve(dkim_dominio, 'TXT')

                # Analizar cada registro TXT para encontrar DKIM
                for registro in registros:
                    texto = registro.to_text()
                    if "v=DKIM1" in texto:
                        encontrados.append({
                            "selector": selector,
                            "registro": texto
                        })
            except Exception:
                continue

        return encontrados
    except Exception:
        return None



def extraer_selector_dkim(cabecera):

    selector = None
    dominio = None

    for parte in cabecera.split(";"):
        parte = parte.strip()

        if parte.startswith("s="):
            selector = parte[2:]

        elif parte.startswith("d="):
            dominio = parte[2:]

    return selector, dominio


def seleccionar_selectores_personalizados():
    selectores = cargar_selectores()
    if not selectores:
        print("No se encontraron selectores predefinidos.")
        return []

    print("\nSelectores disponibles:")
    for idx, selector in enumerate(selectores, start=1):
        print(f"{idx}. {selector}")

    print("\nIntroduce los números de los selectores que quieres usar separados por comas.")
    seleccion = input("Ejemplo: 1,3,5: ").strip()
    if not seleccion:
        print("No se seleccionó ningún selector.")
        return []

    indices = []
    try:
        indices = [int(x.strip()) for x in seleccion.split(",") if x.strip()]
    except ValueError:
        print("Entrada no válida. Usa números separados por comas.")
        return []

    selectores_seleccionados = []
    for indice in indices:
        if 1 <= indice <= len(selectores):
            selectores_seleccionados.append(selectores[indice - 1])
        else:
            print(f"Índice fuera de rango: {indice}")

    if not selectores_seleccionados:
        print("No se seleccionaron selectores válidos.")

    return selectores_seleccionados


def analizar_dkim_eml(dominio, ruta_eml=None):

    # Configurar DNS
    resolver = dns.resolver.Resolver()
    resolver.nameservers = ['8.8.8.8']
    resolver.lifetime = 10

    try:
        # Si no se proporciona ruta_eml, buscar archivos .eml en la carpeta Correos
        if ruta_eml is None:
            carpeta_correos = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'Correos'))
            eml_files = []
            if os.path.isdir(carpeta_correos):
                for f in os.listdir(carpeta_correos):
                    if f.lower().endswith('.eml'):
                        eml_files.append(os.path.join(carpeta_correos, f))

            if not eml_files:
                print("\nNo se encontraron ficheros .eml en la carpeta Correos.")
                return None

            # Si hay varios, permitir seleccionar; si solo uno, usarlo
            if len(eml_files) == 1:
                ruta_eml = eml_files[0]
                print(f"\nUsando fichero .eml encontrado: {os.path.basename(ruta_eml)}")
            else:
                print("\nFicheros .eml encontrados:")
                for i, fpath in enumerate(eml_files, 1):
                    print(f"{i}. {os.path.basename(fpath)}")
                try:
                    idx = int(input("Seleccione el número del fichero .eml a usar: "))
                    ruta_eml = eml_files[idx - 1]
                except Exception:
                    print("Selección inválida.")
                    return None

        # Leer el correo
        with open(ruta_eml, "rb") as archivo:
            mensaje = BytesParser(policy=policy.default).parse(archivo)

        # Obtener cabecera DKIM
        cabecera_dkim = mensaje.get("DKIM-Signature")

        if not cabecera_dkim:
            print("\nNo se encontró ninguna cabecera DKIM-Signature en el .eml seleccionado.")
            return None

        # Extraer selector y dominio
        selector, dominio_firma = extraer_selector_dkim(cabecera_dkim)

        if not selector:
            print("\nNo se pudo extraer el selector DKIM.")
            return None

        print(f"\nSelector encontrado: {selector}")

        if dominio_firma and dominio_firma != dominio:
            print(f"Dominio firmado: {dominio_firma}")

        # Añadir selector al listado si no existe
        selectores_actuales = cargar_selectores()
        if selector not in selectores_actuales:
            selectores_actuales.append(selector)
            if guardar_selectores(selectores_actuales):
                print(f"Selector '{selector}' añadido a los selectores predefinidos.")

        # Construir consulta DNS
        if dominio_firma == dominio:
            registro_dkim = (f"{selector}._domainkey.{dominio}")
        else:
            registro_dkim = (f"{selector}._domainkey.{dominio_firma}")

        print(f"Consultando: {registro_dkim}")

        registros = resolver.resolve(registro_dkim, 'TXT')

        encontrados = []

        for registro in registros:
            texto = registro.to_text()
            if "v=DKIM1" in texto:
                encontrados.append({
                    "selector": selector,
                    "registro": texto
                })

        return encontrados

    except dns.resolver.NXDOMAIN:
        print("\nEl registro DKIM no existe.")
        return None

    except dns.resolver.NoAnswer:
        print("\nNo se obtuvo respuesta DNS.")
        return None

    except FileNotFoundError:
        print("\nNo se encontró el fichero .eml.")
        return None

    except Exception as e:
        print(f"\nError durante el análisis DKIM avanzado: {e}")
        return None