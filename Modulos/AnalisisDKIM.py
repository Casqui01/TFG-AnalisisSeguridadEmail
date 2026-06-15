import dns.resolver
from email import policy
from email.parser import BytesParser

def analizar_dkim_simple(dominio):

    # Configurar DNS
    resolver = dns.resolver.Resolver()
    resolver.nameservers = ['8.8.8.8']
    resolver.lifetime = 10

    # Selectores comunes
    selectores = [
        "default",
        "google",
        "googlemail",
        "selector1",
        "selector2",
        "selector3",
        "protonmail",
        "ymaildom",
        "ysmtpdom",
        "yahoo",
        "mail",
        "apple",
        "icloud",
        "sig1",
        "sig2",
        "zoho",
        "zmail",
        "zm"
    ]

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

            except:
                continue

        return encontrados

    except:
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



def analizar_dkim_avanzado(dominio):

    # Configurar DNS
    resolver = dns.resolver.Resolver()
    resolver.nameservers = ['8.8.8.8']
    resolver.lifetime = 10

    try:

        # Escribir ruta del fichero .eml
        ruta_eml = input("\nIntroduce la ruta del fichero .eml: ")

        # Leer el correo
        with open(ruta_eml, "rb") as archivo:
            mensaje = BytesParser(policy=policy.default).parse(archivo)

        # Obtener cabecera DKIM
        cabecera_dkim = mensaje.get("DKIM-Signature")

        if not cabecera_dkim:
            print("\nNo se encontró ninguna cabecera DKIM-Signature.")
            return None

        # Extraer selector y dominio
        selector, dominio_firma = extraer_selector_dkim(cabecera_dkim)

        if not selector:
            print("\nNo se pudo extraer el selector DKIM.")
            return None

        print(f"\nSelector encontrado: {selector}")

        if dominio_firma:
            print(f"Dominio firmado: {dominio_firma}")

        # Construir consulta DNS
        registro_dkim = (f"{selector}._domainkey.{dominio_firma}")

        print(f"Consultando: {registro_dkim}")

        registros = resolver.resolve(registro_dkim, 'TXT')

        encontrados = []

        for registro in registros:

            texto = registro.to_text()

            if "v=DKIM1" in texto:

                encontrados.append({
                    "selector": selector,
                    "dominio": dominio_firma,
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