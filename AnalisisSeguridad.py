from Modulos.AnalisisSPF import analizar_spf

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