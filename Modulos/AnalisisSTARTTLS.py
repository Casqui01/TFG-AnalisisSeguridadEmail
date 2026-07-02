import smtplib
from Modulos.AnalisisMX import analizar_mx

def analizar_starttls(dominio):

    try:
        # Obtener registros MX
        mx = analizar_mx(dominio)

        if not mx:
            return False, None

        # Obtener servidor principal
        servidor_mx = str(mx[0]["servidor"])

        # Conectarse al servidor SMTP
        smtp = smtplib.SMTP(servidor_mx, 25, timeout=10)

        # Identificarse
        smtp.ehlo()

        # Comprobar STARTTLS
        soporta = smtp.has_extn('STARTTLS')

        smtp.quit()

        return soporta, servidor_mx

    except:
        return False, None