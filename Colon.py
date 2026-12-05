# COLON DIGITAL - CLN
# La moneda de El Salvador
# Creador: Satoshi Colon
# Suministro total: 21,000,000,000 CLN

import hashlib
import time
import secrets

print("=========================================")
print("  COLON DIGITAL - CLN - BIENVENIDO")
print("  Por Satoshi Colon")
print("=========================================")

print("\n--- CREANDO TU BILLETERA ---")
llave_privada = secrets.token_hex(32)
direccion_publica = "CLN-" + hashlib.sha256(llave_privada.encode()).hexdigest()[:30]

print("GUARDA ESTO EN PAPEL, NO LE TOMES FOTO:")
print(f"LLAVE PRIVADA: {llave_privada}")
print(f"TU DIRECCION PARA RECIBIR: {direccion_publica}")
print("Saldo inicial: 0 CLN")

saldo = 0
bloque_numero = 1
recompensa = 50

print("\n--- EMPEZANDO A MINAR CLN ---")

for i in range(3):
    print(f"\nBuscando Bloque #{bloque_numero}...")
    nonce = 0
    while True:
        datos = f"CLN-bloque-{bloque_numero}-{nonce}-{direccion_publica}"
        hash_bloque = hashlib.sha256(datos.encode()).hexdigest()
        if hash_bloque.startswith("0000"):
            break
        nonce += 1

    print(f"BLOQUE ENCONTRADO! Bloque #{bloque_numero}")
    print(f"Hash: {hash_bloque}")
    print(f"Nonce: {nonce}")
    saldo += recompensa
    print(f"Ganaste: {recompensa} CLN")
    print(f"Tu saldo ahora: {saldo} CLN")
    bloque_numero += 1
    time.sleep(1)

print("\n=========================================")
print(f"FELICIDADES! Ya minaste tus primeros CLN")
print(f"Tu saldo final: {saldo} CLN")
print(f"Tu direccion: {direccion_publica}")
print("Ya sos minero de Colon Digital")
print("=========================================")
