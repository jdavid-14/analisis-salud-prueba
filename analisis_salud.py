import pandas as pd

print("--- INICIANDO ANÁLISIS DE DATOS ---")

datos = {
    'Paciente': ['Ana', 'Beto', 'Carla', 'Daniel'],
    'Edad': [30, 45, 28, 60],
    'Nivel_Azucar': [90, 140, 85, 150]
}

df = pd.DataFrame(datos)

# Filtrar pacientes en riesgo
riesgo = df[df['Nivel_Azucar'] > 100]

print(df)
print("\n--- PACIENTES EN RIESGO ---")
print(riesgo)