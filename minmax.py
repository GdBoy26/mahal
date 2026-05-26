import math

def minmax(depth,node_index,is_max,leaves,h):
    if depth == h:
        return leaves[node_index]
    
    if is_max:
        return max(
            minmax(depth+1,node_index*2,False,leaves,h),
            minmax(depth+1,node_index*2+1,False,leaves,h)
        )
    else:
        return min(
            minmax(depth+1,node_index*2,True,leaves,h),
            minmax(depth+1,node_index*2+1,True,leaves,h)
        )

leaves = [3,4,8,6,-1,-5,7,2]
h=int(math.log2(len(leaves)))
print(minmax(0,0,True,leaves,h))