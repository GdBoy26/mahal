import math

def alphabeta(depth,node_index,is_max,values,alpha,beta,h):
    if depth == h:
        return values[node_index]
    
    if is_max:
        best = -999
        for i in range(2):
            val = alphabeta(depth+1,node_index*2+i,False,values,alpha,beta,h)
            best =max(best,val)
            alpha =max(alpha,best)

            if alpha>=beta:
                break
        return best
    else:
        best = 999
        for i in range(2):
            val = alphabeta(depth+1,node_index*2+1,False,values,alpha,beta,h)
            best = min(best,val)
            beta = min(beta,best)

            if alpha>=beta:
                break
        return best

values = [4,6,8,-1,-7,9,2,6]
h=int(math.log2(len(values)))
print(alphabeta(0,0,True,values,-999,999,h))