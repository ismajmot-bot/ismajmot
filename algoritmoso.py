contraseñav = 123
limite = 3
registros = []

horas_fijas = ["12:30", "15:40", "18:20", "20:10", "22:00"]
ips_fijas = ["192.168.1.45", "192.168.1.20", "203.0.113.77", "10.0.0.22", "10.0.0.5"]
fecha_fija = "2025-09-01"

total_ingresos_exitosos = 0
total_intentos_fallidos = 0

for i in range(5):
    print(f"--- Registro de Usuario {i+1} ---")
    nombre = input("Ingrese nombre de usuario: ")
    
    hora_usuario = horas_fijas[i]
    ip_usuario = ips_fijas[i]
    
    intentos_usuario = 0
    acceso_confirmado = False
    
    while acceso_confirmado == False and intentos_usuario < limite:
        intento = int(input(f"Contrasena para {nombre}: "))
        
        if intento == contraseñav:
            print("Acceso correcto")
            registros.append((fecha_fija, hora_usuario, nombre, ip_usuario, 'EXITOSO'))
            acceso_confirmado = True
            total_ingresos_exitosos = total_ingresos_exitosos + 1
        else:
            intentos_usuario = intentos_usuario + 1
            total_intentos_fallidos = total_intentos_fallidos + 1
            print("Contrasena incorrecta")
            registros.append((fecha_fija, hora_usuario, nombre, ip_usuario, 'FALLIDO'))
            
            if intentos_usuario == limite:
                print("Limite de intentos alcanzado")

print("\nregistros = [")
for reg in registros:
    print(f" {reg},")
print("]")

print("\n--- RESUMEN FINAL ---")
print("Total de ingresos exitosos:", total_ingresos_exitosos)
print("Total de todos los intentos fallidos:", total_intentos_fallidos)
