print("=======================")
print("     PATIENT CARD      ")
print("=======================")


nombre_paciente = "Alejandro"
edad = 20
altura = 1.75
peso = 67
frecuencia_cardiaca = 110
temperatura = 36
saturacion_oxigeno = 88


imc = peso/altura**2
diferencia_temperatura = 37-temperatura
diferencia_saturacion = 100-saturacion_oxigeno

grupo_sanguineo = "A+"
presion_arterial = 47


print("Nombre: ", nombre_paciente)
print("Edad: ", edad, " años")
print("Altura: " , altura, " m")
print("Peso: ", peso, " kg")
print("Frecuencia cardiaca: ", frecuencia_cardiaca, " bpm")
print("Temperatura: ", temperatura, " ºC")
print("Saturacion : ", saturacion_oxigeno, " %")
print("IMC :" , imc)
print("Diferencia de temperatura :", diferencia_temperatura)
print("Difencia de saturación: ", diferencia_saturacion)
print("Grupo sanguineo: ", grupo_sanguineo)
print("Presion arterial: ", presion_arterial)
