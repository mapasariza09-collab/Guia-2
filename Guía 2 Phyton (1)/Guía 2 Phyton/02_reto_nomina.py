def calcular_salario_neto(salario_base: float, bonificacion: float = 0.0) -> float:
    salario_neto= salario_base - (salario_base * 0.08)
    salario_neto += bonificacion
    return salario_neto

salario = 2000000
bono = 200000


resultado = calcular_salario_neto(salario, bono)


print(f"El salario neto es: ${resultado}")
exit()