def suma_entre(lista, inicio, fin, indice=0, dentro=False):

    if indice == len(lista):
        return 0

    if lista[indice] == inicio:
        return suma_entre(lista, inicio, fin, indice + 1, True)
  
    if lista[indice] == fin:
        return 0
    
    if dentro:
        return lista[indice] + suma_entre(lista, inicio, fin, indice + 1, True)

    return suma_entre(lista, inicio, fin, indice + 1, False)



n = int(input("Ingrese cantidad de números: "))

numeros = []

for i in range(n):
    valor = int(input(f"Ingrese número {i+1}: "))
    numeros.append(valor)

print("\nLista:", numeros)

pi = int(input("Ingrese posición inicial: "))
pf = int(input("Ingrese posición final: "))

resultado = suma_entre(numeros, pi, pf)

print("\nResultado =", resultado)