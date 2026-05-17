import numpy as np

# Задание 2

# 2а - матрица смежности
mat = np.zeros((5,5), dtype = int)
reb = [(0,1),(0,3),(4,1),(1,3),(3,2),(4,3),(4,0),(1,2)]
for i, j in reb:
    mat[i][j] = 1
print("Матрица смежности:")
print(mat)

# 2б - матрица инцидентности
inc = np.zeros((5,8), dtype = int)
for n,(a,b) in enumerate(reb):
    inc[a][n] = 1
    inc[b][n] = -1
print("Матрица инцидентности:")
print(inc)

# 2в - список смежности
spis = {}
for v in range(5):
    spis[v] = []
for a,b in reb:
    spis[a].append(b)
print("Список смежности:")
for v in range(5):
    print(f"{v}: {spis[v]}")

# 2г - список дуг
print("Список дуг:", reb)

# 2д - упорядоченный список дуг
reb2 = sorted(reb)
smesh = [0]*6
tek = 0
for v in range(5):
    smesh[v] = tek
    for x,y in reb2:
        if x == v:
            tek += 1
smesh[5] = len(reb2)
print("Упорядоченный список дуг:", reb2)
print("Смещения:", smesh)

# Задание 3

def get_edges(graf, tip, vers, sm=None):
    out = []
    
    if tip == "matr":
        for j in range(5):
            if graf[vers][j] == 1:
                out.append((vers, j))
    
    elif tip == "inc":
        for e in range(8):
            if graf[vers][e] == -1:
                for v2 in range(5):
                    if graf[v2][e] == 1:
                        out.append((vers, v2))
    
    elif tip == "list":
        for v2 in graf[vers]:
            out.append((vers, v2))
    
    elif tip == "edges":
        for a,b in graf:
            if a == vers:
                out.append((a,b))
    
    elif tip == "ordered":
        start = sm[vers]
        end = sm[vers+1]
        for k in range(start, end):
            out.append(graf[k])
    
    return out

print("Проверка задания 3:")
print("Из 4 (мат смежности):", get_edges(mat, "matr", 4))
print("Из 4 (список смежности):", get_edges(spis, "list", 4))
print("Из 4 (упорядоченный):", get_edges(reb2, "ordered", 4, smesh))


# Задание 4

def convert(graf, from_tip, to_tip, sm=None):
    if from_tip == "matr":
        all_reb = []
        for i in range(5):
            for j in range(5):
                if graf[i][j] == 1:
                    all_reb.append((i,j))
    
    elif from_tip == "inc":
        all_reb = []
        for e in range(8):
            start = None
            end = None
            for v in range(5):
                if graf[v][e] == -1:
                    start = v
                elif graf[v][e] == 1:
                    end = v
            if start is not None:
                all_reb.append((start, end))
    
    elif from_tip == "list":
        all_reb = []
        for a in range(5):
            for b in graf[a]:
                all_reb.append((a,b))
    
    elif from_tip == "edges":
        all_reb = graf.copy()
    
    elif from_tip == "ordered":
        all_reb = []
        for v in range(5):
            for k in range(sm[v], sm[v+1]):
                all_reb.append((v, graf[k]))
    
    if to_tip == "matr":
        res = np.zeros((5,5), dtype=int)
        for a,b in all_reb:
            res[a][b] = 1
        return res
    
    elif to_tip == "inc":
        res = np.zeros((5, len(all_reb)), dtype=int)
        for n,(a,b) in enumerate(all_reb):
            res[a][n] = 1
            res[b][n] = -1
        return res
    
    elif to_tip == "list":
        res = {}
        for v in range(5):
            res[v] = []
        for a,b in all_reb:
            res[a].append(b)
        return res
    
    elif to_tip == "edges":
        return all_reb
    
    elif to_tip == "ordered":
        res = sorted(all_reb)
        new_sm = [0]*6
        t = 0
        for v in range(5):
            new_sm[v] = t
            for x,y in res:
                if x == v:
                    t += 1
        new_sm[5] = len(res)
        return (res, new_sm)

print("Проверка задания 4:")
print("Из списка смежности в матрицу:")
new_mat = convert(spis, "list", "matr")
print(new_mat)
print("Из матрицы в список:")
new_list = convert(mat, "matr", "list")
print(new_list)
print("Из списка в упорядоченный:")
ordered, offs = convert(spis, "list", "ordered")
print("Дуги:", ordered)
print("Смещения:", offs)
