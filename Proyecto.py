texto = input("Escriba el texto: ")
letras = []

texto = texto.lower()
letras.append(input("Ingresa la primera letra: ").lower())
letras.append(input("Ingresa la segunda letra: ").lower())
letras.append(input("Ingresa la tercera letra: ").lower())

print("\n")
print("Cantidad de letras")
cantidad = texto.count(letras[0])
cantidad2 = texto.count(letras[1])
cantidad3 = texto.count(letras[2])

print(f"Hemos encontrado la letra {letras[0]}: repetida {cantidad} veces")
print(f"Hemos encontrado la letra {letras[1]}: repetida {cantidad2} veces")
print(f"Hemos encontrado la letra {letras[2]}: repetida {cantidad3} veces")

print("\n")
print("Cantidad de palabras")
palabras = texto.split(" ")
print(f"Hemos encontrado {len(palabras)} palabras en tu texto")

print("\n")
print("Primera letra y ultima letra")
primera_letra = texto[0]
ultima_letra = texto[len(texto) - 1]
print(f"La primera letra es: {primera_letra}")
print(f"La ultima letra es: {ultima_letra}")

print("\n")
print("Texto invertido")
palabras.reverse()
texto_invertido = " ".join(palabras)
print(f"Tu texto invertido es: {texto_invertido}")

print("\n")
print("Buscando la palabra Python")
encontrar = "python" in texto
dict = {True: "si", False: "no"}
print(f"La palabra Python: {dict[encontrar]} se encuentra en el texo")