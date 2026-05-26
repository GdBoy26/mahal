variables = ['A','B','C','D']
graph = {
    'A':['B','C'],
    'B':['A','C','D'],
    'C':['B','A','D'],
    'D':['B','C']
}
colour = ['Red','Green','Blue']

def backtracking(assignment):
    if len(assignment)==len(variables):
        return assignment
    
    var = [v for v in variables if v not in assignment][0]

    for c in colour:
        if all(assignment.get(i)!=c for i in graph[var]):
            assignment[var]=c

            result = backtracking(assignment)
            if result:
                return result
            del assignment[var]
    return None

print(backtracking({}))