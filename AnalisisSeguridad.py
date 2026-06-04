from Modulos.AnalisisSPF import analizar_spf
from Modulos.AnalisisDMARC import analizar_dmarc
from Modulos.AnalisisDKIM import analizar_dkim
from Modulos.AnalisisMX import analizar_mx
from Modulos.AnalisisSTARTTLS import analizar_starttls
from Modulos.GeneradorPDF import generar_pdf

puntuacion = 0

print("=====================================")
print("=== ANALIZADOR DE SEGURIDAD EMAIL ===")
print("=====================================\n")

# DOMINIOS: gmail.com, outlook.com, yahoo.com, proton.me
dominio = input("Introduce un dominio: ").strip().lower()

dominio = dominio.replace("https://", "")
dominio = dominio.replace("http://", "")
dominio = dominio.replace("www.", "")
dominio = dominio.split("/")[0]


# SPF
print("\n[ --- SPF --- ]")

spf = analizar_spf(dominio)

if spf:
    print("SPF encontrado:")
    print(spf)
    puntuacion += 1
else:
    print("No se encontró SPF")



# DMARC
print("\n[ --- DMARC --- ]")

dmarc = analizar_dmarc(dominio)

if dmarc:
    print("DMARC encontrado:")
    print(dmarc)
    puntuacion += 1
else:
    print("No se encontró DMARC")



# DKIM
print("\n[ --- DKIM --- ]")

dkim = analizar_dkim(dominio)

if dkim:
    print("Registros DKIM encontrados:")
    for key in dkim:
        print(f"Selector: {key['selector']}")
        print(f"Registro: {key['registro']}\n")
    puntuacion += 1
else:
    print("No se encontraron registros DKIM (o no son públicos)")



# MX
print("\n[ --- MX --- ]")

mx = analizar_mx(dominio)

if mx:
    print("Registros MX encontrados:")
    for servidor in mx:
        print(f"Prioridad: {servidor['prioridad']}")
        print(f"Servidor: {servidor['servidor']}\n")
    puntuacion += 1
else:
    print("No se encontraron registros MX")



# STARTTLS
print("\n[ --- STARTTLS --- ]")

tls, servidor = analizar_starttls(dominio)

if tls:
    print(f"Servidor principal: {servidor}")
    print("El servidor soporta STARTTLS")
    puntuacion += 1
else:
    if servidor:
        print(f"Servidor principal: {servidor}")
    print("El servidor NO soporta STARTTLS")



# PUNTUACIÓN FINAL
print("\n=======================")
print("=== RESULTADO FINAL ===")
print("=======================\n")

print(f"Puntuación: {puntuacion}/5")

clasificacion = ""

match puntuacion:
    case 5:
        print("-- Excelente: El dominio tiene una configuración de seguridad email completa.")
        clasificacion = "Excelente"
    case 4:
        print("-- Muy bueno: El dominio tiene la mayoría de las medidas de seguridad implementadas.")
        clasificacion = "Muy bueno"
    case 3:
        print("-- Regular: El dominio tiene algunas medidas de seguridad implementadas.")
        clasificacion = "Regular"
    case 2:
        print("-- Bajo: El dominio necesita mejorar su configuración de seguridad email.")
        clasificacion = "Bajo"
    case 1 | 0:
        print("-- Crítico: El dominio tiene graves problemas de seguridad email.")
        clasificacion = "Crítico"
    case _:
        print("-- ERROR")
print("\n")



# EXPORTAR RESULTADOS
exportar = input("¿Desea exportar el informe a PDF? (s/n): ").lower()

if exportar == "s":
    generar_pdf(dominio, spf, dmarc, dkim, mx, tls, puntuacion, clasificacion)
    print(f"Informe generado: Informe_{dominio}.pdf")