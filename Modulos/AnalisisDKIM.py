import dns.resolver

def analizar_dkim(dominio):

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