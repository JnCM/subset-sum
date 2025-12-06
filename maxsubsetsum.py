def exhaustive_search(S,t):
    subsets = [[]]
    max_found = 0

    for x in S:
        new_subsets = []
        
        for subset in subsets:
            new_subset = subset + [x]
            new_sum = sum(new_subset)

            if new_sum <= t:
                if new_sum > max_found:
                    max_found = new_sum
            
            new_subsets.append(new_subset)
            
        subsets.extend(new_subsets)
    
    return max_found

# def run_backtracking(S, t):
#     return self.backtracking(S, len(S), t)

def backtracking(self, S, n, t):
    if t == 0 or n == 0:
        return 0
    
    if S[n-1] > t:
        return self.backtracking(S, n-1, t)
    else:
        include = S[n-1] + self.backtracking(S, n-1, t - S[n-1])
        exclude = self.backtracking(S, n-1, t)
    
        return max(include, exclude)

def dp_vector(S, t):
    L = [False] * (t + 1)
    L[0] = True

    for x in S:
        temp_L = list(L)

        for j in range(t - x + 1):
            if temp_L[j] is True:
                L[x+j] = True
    
    for i in range(t, -1, -1):
        if L[i]:
            return i
    
    return 0

def dp_set(S, t):
    L = {0}
    
    for x in S:
        new_sums = set()
        
        for j in L:
            if x+j not in L and x+j <= t:
                new_sums.add(x+j)
        
        L.update(new_sums)
    
    return max(L)

def merge_lists(A, B):
    i = 0
    j = 0
    merged = []
    len_a = len(A)
    len_b = len(B)
    
    while i < len_a and j < len_b:
        if A[i] <= B[j]:
            merged.append(A[i])
            i += 1
        else:
            merged.append(B[j])
            j += 1
    
    merged.extend(A[i:])
    merged.extend(B[j:])
    
    return merged

def trim(L, delta):
    m = len(L)
    l_linha = [L[0]]
    last = L[0]

    for i in range(1, m):
        if L[i] > last * (1 + delta):
            l_linha.append(L[i])
            last = L[i]
    
    return l_linha

def approximation(S, t, e):
    L = [0]
    n = len(S)

    for x in S:
        L = merge_lists(L, [y+x for y in L])
        L = trim(L, e/(2*n))
        L = [y for y in L if y <= t]
    
    return L[-1]
