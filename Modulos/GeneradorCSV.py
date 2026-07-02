import csv
import os
from datetime import datetime


def generar_csv(dominio, spf, dmarc, dkim,  mx, tls, puntuacion, clasificacion):

    # Crear carpeta Informes si no existe
    os.makedirs("Informes", exist_ok=True)

    archivo = "Informes/historico_analisis.csv"

    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    existe = os.path.isfile(archivo)

    with open(archivo, mode="a", newline="", encoding="utf-8") as fichero:

        writer = csv.writer(fichero, delimiter=';')

        if not existe:

            writer.writerow(["Dominio", "Fecha", "SPF", "DMARC", "DKIM", "MX", "STARTTLS", "Puntuacion", "Clasificacion"])

        writer.writerow([dominio, fecha, "Si" if spf else "No", "Si" if dmarc else "No", "Si" if dkim else "No", "Si" if mx else "No", "Si" if tls else "No", puntuacion, clasificacion])