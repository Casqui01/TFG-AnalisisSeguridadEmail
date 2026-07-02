import dns.resolver

def analizar_dmarc(dominio):

    # Construir dominio DMARC
    dmarc_dominio = "_dmarc." + dominio

    # Configurar DNS
    resolver = dns.resolver.Resolver()
    resolver.nameservers = ['8.8.8.8']
    resolver.lifetime = 10

    try:
        registros = resolver.resolve(dmarc_dominio, 'TXT')

        # Analizar cada registro TXT para encontrar DMARC
        for registro in registros:
            texto = registro.to_text()

            if "v=DMARC1" in texto:
                return texto

        return None

    # Manejar excepciones
    except dns.resolver.NXDOMAIN:
        return None

    except dns.resolver.NoAnswer:
        return None

    except dns.resolver.Timeout:
        return None

    except Exception:
        return None