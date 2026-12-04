# Funcion para calcular el total de horas semanales por recurso
def total_horas(recurso):
    total = 0

    for j in range(1,6):
            total = total + recurso[j]

    return total

# Funcion para clasificar jornada de acuerdo a la logica del negocio
def clasificar_jornada (horas):
    if horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"

# Funcion para crear la matriz
def main():
     ingresos = [
          ["Juan", 6,7,5,7,5],
          ["Carlos", 7,7,7,7,7],
          ["Ricardo", 7,9,8,9,8],
          ["Diego", 9,8,7,9,9]
     ]

     # Recorrer cada recurso para calcular el total de horas y clasificar la jornada
     print("---REPORTE DE HORAS SEMANALES POR RECURSO---")

     for i in range(4) :
          nombre = ingresos [i][0]
          horas_semanales = total_horas (ingresos[i])
          estado = clasificar_jornada (horas_semanales)
          print(f"Recurso: {nombre} , Total de horas: {horas_semanales} , Estado: {estado}")
     
main()
           


        

    

