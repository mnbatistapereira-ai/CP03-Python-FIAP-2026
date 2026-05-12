temperaturas = [[28, 31, 34, 33], [25, 27, 29, 28], [32, 35, 36, 34], [24, 26, 25, 27]]

for i in range(len(temperaturas)):
    media_sala = sum(temperaturas[i]) / 4
    print(f"Sala {i + 1}")
    print(f"Média: {media_sala}")

    registros_criticos = 0
    for j in range(len(temperaturas[i])):
        if temperaturas[i][j] >= 33:
            registros_criticos += 1
            maior_risco = f"sala {i + 1}"
    print(f"registros críticos: {registros_criticos}")
    print()

print("sala com maior risco é:", maior_risco)