#Promedio

notas = {
"Matematicas":5.5,
"Programacion":6.2,
"Base de Datos":4.8
}

#calcular el promedio
promedio = sum(notas.values()) / len(notas)
print(promedio)