h=[0,3,-10,18]
def max(lst):
    max=lst[0]
    for x in range(len(lst)):
        if lst[x]>max:
            max=lst[x]
    return max

def min(lst):
    min=lst[0]
    for x in range(len(lst)):
        if lst[x]<min:
            min=lst[x]
    return min

def avg(lst):
    sum=0
    for x in range(len(lst)):
        sum=sum+lst[x]
    return sum/len(lst)

print(min(h))
print(max(h))
print(avg(h))