def largest_cross(grid):
    if not grid:
        return 0

    m = len(grid)
    n = len(grid[0])

    # Matrices auxiliares
    left   = [[0]*n for _ in range(m)]
    right  = [[0]*n for _ in range(m)]
    top    = [[0]*n for _ in range(m)]
    bottom = [[0]*n for _ in range(m)]

    # Llenar left: de izquierda a derecha
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                left[i][j] = (left[i][j-1] + 1) if j > 0 else 1

    # Llenar right: de derecha a izquierda
    for i in range(m):
        for j in range(n-1, -1, -1):
            if grid[i][j] == 1:
                right[i][j] = (right[i][j+1] + 1) if j < n-1 else 1

    # Llenar top: de arriba hacia abajo
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                top[i][j] = (top[i-1][j] + 1) if i > 0 else 1

    # Llenar bottom: de abajo hacia arriba
    for i in range(m-1, -1, -1):
        for j in range(n):
            if grid[i][j] == 1:
                bottom[i][j] = (bottom[i+1][j] + 1) if i < m-1 else 1

    max_size = 0

    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                # El brazo de la cruz está limitado por la dirección más corta
                arm = min(left[i][j], right[i][j], top[i][j], bottom[i][j])
                # Tamaño de la cruz: 4*(arm-1) + 1 celdas
                cross_size = 4 * (arm - 1) + 1
                max_size = max(max_size, cross_size)

    return max_size

# Prueba 1
grid1 = [
    [1,0,1,1,1,1,0,1,1,1],
    [1,0,1,0,1,1,1,0,1,1],
    [1,1,1,0,1,1,0,1,0,1],
    [0,0,0,0,1,0,0,1,0,0],
    [1,1,1,0,1,1,1,1,1,1],
    [1,1,1,1,1,1,1,1,1,0],
    [1,0,0,0,1,0,0,1,0,1],
    [1,0,1,1,1,1,0,0,1,1],
    [1,1,0,0,1,0,1,0,0,1],
    [1,0,1,1,1,1,0,1,0,0]
]
print(largest_cross(grid1))  # → 17

# Prueba 2
grid2 = [
    [1,1,1,1,1,1],
    [1,0,1,1,0,1],
    [0,1,1,0,0,1],
    [1,1,1,1,1,1],
    [1,0,0,1,0,1],
    [1,0,1,1,0,0]
]
print(largest_cross(grid2))  # → 0