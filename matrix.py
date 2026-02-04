def find_seq(mat, seq):
    r = len(mat)
    c = len(mat[0])
    visited = [[False]*c for _ in range(r)]

    for i in range(r):
        for j in range(c):
            if mat[i][j] == seq[0]:
                if dfs(mat, seq, i, j, 0, visited):
                    return True
    return False


def dfs(mat, seq, i, j, k, visited):
    if k == len(seq):
        return True

    if i < 0 or i >= len(mat) or j < 0 or j >= len(mat[0]):
        return False

    if visited[i][j] or mat[i][j] != seq[k]:
        return False

    visited[i][j] = True

    if (dfs(mat, seq, i+1, j, k+1, visited) or
        dfs(mat, seq, i-1, j, k+1, visited) or
        dfs(mat, seq, i, j+1, k+1, visited) or
        dfs(mat, seq, i, j-1, k+1, visited)):
        return True

    visited[i][j] = False   
    return False
