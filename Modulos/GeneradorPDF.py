import os
from datetime import datetime
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, ListFlowable, ListItem)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from Modulos.InterpretacionRegistros import (interpretar_spf, interpretar_dmarc, interpretar_dkim)

def generar_pdf(dominio, spf, dmarc, dkim, mx, tls, puntuacion, clasificacion, modo="simple"):

    # Crear carpeta Informes si no existe
    os.makedirs("Informes", exist_ok=True)

    # Crear PDF
    pdf = SimpleDocTemplate(f"Informes/Informe_{dominio}_{modo}.pdf")

    # Estilos
    estilos = getSampleStyleSheet()

    # Elementos del documento
    elementos = []

    # Fecha actual
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    # ==================================================
    # INTRODUCCIÓN
    # ==================================================

    elementos.append(
        Paragraph(
            "Informe de Seguridad de Correo Electrónico",
            estilos["Title"]
        )
    )

    elementos.append(Spacer(1, 20))

    elementos.append(
        Paragraph(
            f"<b>Dominio analizado:</b> {dominio}",
            estilos["Normal"]
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Fecha del análisis:</b> {fecha}",
            estilos["Normal"]
        )
    )

    elementos.append(
        Paragraph(
            "Herramienta de análisis de seguridad de correo electrónico",
            estilos["Italic"]
        )
    )

    elementos.append(Spacer(1, 20))

    # ==================================================
    # TABLA RESUMEN
    # ==================================================

    datos = [
        ["Mecanismo", "Estado"],
        ["SPF", "Soportado" if spf else "No soportado"],
        ["DMARC", "Soportado" if dmarc else "No soportado"],
        ["DKIM", "Soportado" if dkim else "No soportado"],
        ["MX", "Soportado" if mx else "No soportado"],
        ["STARTTLS", "Soportado" if tls else "No soportado"]
    ]

    tabla = Table(datos)

    tabla.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold')
    ]))

    elementos.append(tabla)

    elementos.append(Spacer(1, 20))

    # ==================================================
    # RESULTADO FINAL
    # ==================================================

    elementos.append(
        Paragraph(
            "Resultado Final",
            estilos["Heading1"]
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Puntuación:</b> {puntuacion}/5",
            estilos["Normal"]
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Clasificación:</b> {clasificacion}",
            estilos["Normal"]
        )
    )

    elementos.append(Spacer(1, 20))

    # ==================================================
    # INFORMACIÓN ADICIONAL
    # ==================================================

    elementos.append(PageBreak())

    elementos.append(
        Paragraph(
            "Información Adicional",
            estilos["Heading1"]
        )
    )

    elementos.append(Spacer(1, 10))

    # ---------------- SPF ----------------

    if spf:

        elementos.append(
            Paragraph(
                "SPF",
                estilos["Heading2"]
            )
        )

        elementos.append(
            Paragraph(
                f"Registro SPF encontrado:",
                estilos["Normal"]
            )
        )

        elementos.append(Spacer(1, 5))

        elementos.append(
            Paragraph(
                f"{spf}",
                estilos["Normal"]
            )
        )

        elementos.append(
            Paragraph(
                "<b>Interpretación del registro:</b>",
                estilos["Heading3"]
            )
        )

        lista = ListFlowable(
            [
                ListItem(
                    Paragraph(explicacion, estilos["Normal"])
                )
                for explicacion in interpretar_spf(spf)
            ],
            bulletType='bullet'
        )

        elementos.append(lista)

        elementos.append(Spacer(1, 10))

    # ---------------- DMARC ----------------

    if dmarc:
    
        elementos.append(
            Paragraph(
                "DMARC",
                estilos["Heading2"]
            )
        )

        elementos.append(
            Paragraph(
                f"Registro DMARC encontrado:",
                estilos["Normal"]
            )
        )

        elementos.append(Spacer(1, 5))

        elementos.append(
            Paragraph(
                f"{dmarc}",
                estilos["Normal"]
            )
        )

        elementos.append(
            Paragraph(
                "<b>Interpretación del registro:</b>",
                estilos["Heading3"]
            )
        )

        lista = ListFlowable(
            [
                ListItem(
                    Paragraph(explicacion, estilos["Normal"])
                )
                for explicacion in interpretar_dmarc(dmarc)
            ],
            bulletType='bullet'
        )

        elementos.append(lista)

        elementos.append(Spacer(1, 10))

    # ---------------- DKIM ----------------

    if dkim:

        elementos.append(
            Paragraph(
                "DKIM",
                estilos["Heading2"]
            )
        )

        elementos.append(
            Paragraph(
                f"Registros DKIM encontrados con diferentes selectores:",
                estilos["Normal"]
            )
        )

        elementos.append(Spacer(1, 5))

        for registro in dkim:

            elementos.append(
                Paragraph(
                    f"<b>Selector:</b> {registro['selector']}",
                    estilos["Normal"]
                )
            )

            elementos.append(
                Paragraph(
                    f"<b>Registro:</b> {registro['registro']}",
                    estilos["Normal"]
                )
            )

            elementos.append(
                Paragraph(
                    "<b>Interpretación del registro:</b>",
                    estilos["Heading3"]
                )
            )

            lista = ListFlowable(
                [
                    ListItem(
                        Paragraph(explicacion, estilos["Normal"])
                    )
                    for explicacion in interpretar_dkim(registro["registro"])
                ],
                bulletType='bullet'
            )

            elementos.append(lista)

            elementos.append(Spacer(1, 30))

        elementos.append(Spacer(1, 5))

    # ---------------- MX ----------------

    if mx:

        elementos.append(
            Paragraph(
                "MX",
                estilos["Heading2"]
            )
        )

        elementos.append(
            Paragraph(
                f"Registros MX encontrados con mayor prioridad:",
                estilos["Normal"]
            )
        )

        elementos.append(Spacer(1, 5))

        for servidor in mx:

            elementos.append(
                Paragraph(
                    f"<b>Prioridad:</b> {servidor['prioridad']}",
                    estilos["Normal"]
                )
            )

            elementos.append(
                Paragraph(
                    f"<b>Servidor:</b> {servidor['servidor']}",
                    estilos["Normal"]
                )
            )

            elementos.append(Spacer(1, 5))

        elementos.append(Spacer(1, 5))

    # ==================================================
    # AÑADIR REFERENCIAS
    # ==================================================

    elementos.append(PageBreak())

    elementos.append(
        Paragraph(
            "Referencias",
            estilos["Heading1"]
        )
    )

    elementos.append(
        Paragraph(
            "Las descripciones e interpretaciones incluidas en este informe se han elaborado a partir de la documentación oficial de los estándares SPF, DKIM, DMARC y STARTTLS definidos por el IETF.",
            estilos["Normal"]
        )
    )

    elementos.append(Spacer(1, 10))

    elementos.append(
        Paragraph(
            '<link href="https://datatracker.ietf.org/doc/html/rfc7208">RFC 7208 - Sender Policy Framework (SPF)</link>',
            estilos["Normal"]
        )
    )

    elementos.append(
        Paragraph(
            '<link href="https://datatracker.ietf.org/doc/html/rfc6376">RFC 6376 - DomainKeys Identified Mail (DKIM)</link>',
            estilos["Normal"]
        )
    )

    elementos.append(
        Paragraph(
            '<link href="https://datatracker.ietf.org/doc/html/rfc7489">RFC 7489 - Domain-based Message Authentication, Reporting and Conformance (DMARC)</link>',
            estilos["Normal"]
        )
    )

    elementos.append(
        Paragraph(
            '<link href="https://datatracker.ietf.org/doc/html/rfc3207">RFC 3207 - SMTP Service Extension for Secure SMTP over TLS</link>',
            estilos["Normal"]
        )
    )

    # ==================================================
    # GENERAR PDF
    # ==================================================

    pdf.build(elementos)