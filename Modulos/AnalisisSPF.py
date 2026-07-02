import dns.resolver

def analizar_spf(dominio):

    # Configurar DNS
    resolver = dns.resolver.Resolver()
    resolver.nameservers = ['8.8.8.8']
    resolver.lifetime = 10

    try:
        registros = resolver.resolve(dominio, 'TXT')

        # Analizar cada registro TXT para encontrar SPF
        for registro in registros:
            texto = registro.to_text()

            if "v=spf1" in texto:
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