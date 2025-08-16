nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))

nf = (nota1 * 0.30) + (nota2 * 0.30) + (nota3 * 0.40)

if nf <= 1.0 and nf <= 1.9:
    print("El estudiante tiene una calificación Deficiente", nf)
elif nf <= 2.0 and nf <= 2.9:
    print("El estudiante tiene una calificación Insuficiente", nf)
elif nf <= 3.0 and nf <= 3.9:
    print("El estudiante tiene una calificación Aceptable", nf)
elif nf <= 4.0 and nf <= 5.0:
    print("El estudiante tiene una calificación Destacado", nf)
