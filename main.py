def eliminacao_gaussiana(matrix : list):
    turn = 0
    r = 0
    biggest = 0

    # 1. Identifica qual é o maior valor naquela coluna
    for row in matrix:
        if abs(row[turn]) > abs(matrix[biggest][turn]):
            biggest = r

        r += 1

    # 2. Coloca o maior valor na diagonal principal
    temp = matrix[biggest][turn]
    matrix[][turn] = AAAAAAAAAAAA
