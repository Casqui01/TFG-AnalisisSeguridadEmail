def interpretar_spf(registro):

    registro = registro.replace('"', '')

    explicaciones = []

    # Separar elementos del registro SPF
    parametros = registro.split()

    if "v=spf1" in parametros:
        explicaciones.append(
            "v=spf1: identifica el registro como una política SPF válida."
        )

    if any(p.startswith("a") and not p.startswith("all") for p in parametros):
        explicaciones.append(
            "a: autoriza el servidor x del dominio para enviar correo."
        )

    if any(p.startswith("mx") for p in parametros):
        explicaciones.append(
            "mx: autoriza los servidores MX del dominio para enviar correo."
        )

    if any(p.startswith("ptr") for p in parametros):
        explicaciones.append(
            "ptr: autoriza los servidores con nombre de host inverso válido para enviar correo (mecanismo deprecado, no recomendado)."
        )

    if any(p.startswith("ip4:") for p in parametros):
        explicaciones.append(
            "ip4: autoriza una dirección IPv4 específica o rango CIDR para enviar correo."
        )

    if any(p.startswith("ip6:") for p in parametros):
        explicaciones.append(
            "ip6: autoriza una dirección IPv6 específica o rango CIDR para enviar correo."
        )

    if any(p.startswith("exists:") for p in parametros):
        explicaciones.append(
            "exists: autoriza si existe un registro x en el dominio especificado mediante macros."
        )

    if any(p.startswith("include:") for p in parametros):
        explicaciones.append(
            "include: autoriza los servidores definidos en otro registro SPF."
        )

    if any(p.startswith("redirect=") for p in parametros):
        explicaciones.append(
            "redirect: delega completamente la política SPF en otro registro SPF."
        )

    if any(p.startswith("exp=") for p in parametros):
        explicaciones.append(
            "exp: especifica un dominio cuyo registro TXT contiene un mensaje de explicación personalizado para fallos de SPF."
        )

    if "-all" in parametros:
        explicaciones.append(
            "-all: rechazo estricto de servidores no autorizados."
        )

    if "~all" in parametros:
        explicaciones.append(
            "~all: fallo suave para servidores no autorizados."
        )

    if "?all" in parametros:
        explicaciones.append(
            "?all: no se define una política específica para servidores no autorizados."
        )

    if "+all" in parametros:
        explicaciones.append(
            "+all: permite cualquier servidor, por lo que no proporciona protección efectiva frente a la suplantación."
        )

    return explicaciones


def interpretar_dmarc(registro):

    registro = registro.replace('"', '')

    explicaciones = []

    # Separar parámetros individuales
    parametros = [p.strip() for p in registro.split(";")]

    if "v=DMARC1" in parametros:
        explicaciones.append(
            "v=DMARC1: identifica el registro como una política DMARC válida."
        )

    if "p=none" in parametros:
        explicaciones.append(
            "p=none: solo monitorización."
        )

    if "p=quarantine" in parametros:
        explicaciones.append(
            "p=quarantine: los mensajes sospechosos deben tratarse como potencialmente peligrosos."
        )

    if "p=reject" in parametros:
        explicaciones.append(
            "p=reject: los mensajes sospechosos deben rechazarse."
        )

    if "sp=none" in parametros:
        explicaciones.append(
            "sp=none: no se aplica ninguna política a los subdominios."
        )

    if "sp=quarantine" in parametros:
        explicaciones.append(
            "sp=quarantine: aplica la política de cuarentena a los subdominios."
        )

    if "sp=reject" in parametros:
        explicaciones.append(
            "sp=reject: aplica la política de rechazo a los subdominios."
        )

    if "fo=0" in parametros:
        explicaciones.append(
            "fo=0: genera informes de fallos si TODOS los mecanismos de autenticación (SPF, DKIM) fallan en producir un resultado alineado."
        )

    if "fo=1" in parametros:
        explicaciones.append(
            "fo=1: genera informes de fallos si CUALQUIER mecanismo de autenticación (SPF, DKIM) produce algo diferente a un resultado alineado de 'pass'."
        )

    if "fo=d" in parametros:
        explicaciones.append(
            "fo=d: genera informes de fallo de DKIM si el mensaje tenía una firma que falló en la evaluación, independientemente de su alineación."
        )
    
    if "fo=s" in parametros:
        explicaciones.append(
            "fo=s: genera informes de fallo de SPF si el mensaje falló en la evaluación de SPF, independientemente de su alineación."
        )

    if "aspf=s" in parametros:
        explicaciones.append(
            "aspf=s: alineación estricta para SPF."
        )

    if "aspf=r" in parametros:
        explicaciones.append(
            "aspf=r: alineación permisiva para SPF."
        )

    if "adkim=s" in parametros:
        explicaciones.append(
            "adkim=s: alineación estricta para DKIM."
        )

    if "adkim=r" in parametros:
        explicaciones.append(
            "adkim=r: alineación permisiva para DKIM."
        )

    for parametro in parametros:

        if parametro.startswith("rua="):
            explicaciones.append(
                "rua: dirección de recepción de informes agregados."
            )

        if parametro.startswith("ruf="):
            explicaciones.append(
                "ruf: dirección de recepción de informes forenses."
            )

        if parametro.startswith("rf="):
            explicaciones.append(
                "rf: formato de los informes."
            )

        if parametro.startswith("ri="):
            explicaciones.append(
                "ri: intervalo solicitado entre informes agregados en segundos."
            )

        if parametro.startswith("pct="):
            explicaciones.append(
                "pct: porcentaje de mensajes al que se aplica la política."
            )
    return explicaciones


def interpretar_dkim(registro):

    registro = registro.replace('"', '')

    explicaciones = []

    # Separar parámetros individuales
    parametros = [p.strip() for p in registro.split(";")]

    if "v=DKIM1" in parametros:
        explicaciones.append(
            "v=DKIM1: identifica el registro como una clave DKIM válida."
        )

    if "k=rsa" in parametros:
        explicaciones.append(
            "k=rsa: utiliza criptografía RSA para la generación y verificación de firmas digitales."
        )

    for parametro in parametros:

        if parametro.startswith("p="):
            explicaciones.append(
                "p: contiene la clave pública utilizada para verificar las firmas DKIM."
            )

        if parametro.startswith("n="):
            explicaciones.append(
                "n: incluye información adicional asociada a la clave DKIM."
            )

        if parametro.startswith("h="):
            explicaciones.append(
                "h: especifica los algoritmos de hash aceptables (ej: sha1, sha256) que pueden utilizarse para verificar las firmas DKIM."
            )

        if parametro.startswith("s="):
            explicaciones.append(
                "s: especifica el tipo de servicio al que se aplica la clave DKIM."
            )
        
        if parametro.startswith("t="):
            explicaciones.append(
                "t: especifica las flags/banderas."
            )

    return explicaciones