def exhaustive_search(S, t):
    subsets = [[]]
    found = False

    for x in S:
        new_subsets = []
        
        for subset in subsets:
            new_subset = subset + [x]

            if sum(new_subset) == t:
                found = True
            
            new_subsets.append(new_subset)
            
        subsets.extend(new_subsets)
    
    return found

# def run_backtracking(S, t):
#     return backtracking(S, 0, t)

def backtracking(S, i, t):
    if t == 0:
        return True
    
    if i >= len(S):
        return False
    
    if S[i] <= t:
        found = backtracking(S, i+1, t - S[i])
    
        if found:
            return True
    
    return backtracking(S, i+1, t)

def dp_vector(S, t):
    L = [False] * (t + 1)
    L[0] = True

    for x in S:
        temp_L = list(L)

        for j in range(t - x + 1):
            if temp_L[j] is True:
                L[x+j] = True
    
    return L[t]

def dp_set(S, t):
    L = {0}
    
    for x in S:
        new_sums = set()
        
        for j in L:
            if x+j not in L:
                new_sums.add(x+j)
        
        L.update(new_sums)
    
    return t in L
