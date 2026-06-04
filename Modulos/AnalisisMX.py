import dns.resolver

def analizar_mx(dominio):

    # Configurar DNS
    resolver = dns.resolver.Resolver()
    resolver.nameservers = ['8.8.8.8']
    resolver.lifetime = 10

    try:
        # Obtener registros MX
        registros = resolver.resolve(dominio, 'MX')

        # Ordenar:
        # 1º por prioridad
        # 2º por nombre del servidor
        registros_ordenados = sorted(registros, key=lambda x: (x.preference, str(x.exchange)))

        # Agrupar resultados
        resultado = []

        for registro in registros_ordenados:
            resultado.append({
                "prioridad": registro.preference,
                "servidor": str(registro.exchange)
            })

        return resultado

    # Manejar excepciones
    except:
        return None