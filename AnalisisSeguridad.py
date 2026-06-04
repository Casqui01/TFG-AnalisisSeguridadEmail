from Modulos.AnalisisSPF import analizar_spf
from Modulos.AnalisisDMARC import analizar_dmarc
from Modulos.AnalisisDKIM import analizar_dkim
from Modulos.AnalisisMX import analizar_mx
from Modulos.AnalisisSTARTTLS import analizar_starttls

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
else:
    print("No se encontró SPF")



# DMARC
print("\n[ --- DMARC --- ]")

dmarc = analizar_dmarc(dominio)

if dmarc:
    print("DMARC encontrado:")
    print(dmarc)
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
else:
    print("No se encontraron registros MX")



# STARTTLS
print("\n[ --- STARTTLS --- ]")

tls, servidor = analizar_starttls(dominio)

if tls:
    print(f"Servidor principal: {servidor}")
    print("El servidor soporta STARTTLS")
else:
    if servidor:
        print(f"Servidor principal: {servidor}")
    print("El servidor NO soporta STARTTLS")