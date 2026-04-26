def partition(a,low,high):
    pivot = a[high]
    i = low-1

    for j in range(low,high):
        if a[j]<= pivot:
            i+=1
            a[i],a[j] = a[j],a[i]
    (a[i+1],a[high]) = (a[high],a[i+1]) 
    return (i+1)

def quick_sorting(a,low,high):
    if low<high:
        pi = partition(a,low,high)
        quick_sorting(a,low,pi-1)
        quick_sorting(a,pi+1,high)

a=[]
n  = int(input("Enter The number of values:"))
for k in range(n):
    value = int(input('Enter your integer Value:'))
    a.append(value)
print('Your Entered Array is :',a)
quick_sorting(a,0,n-1)
print('The Sorted Array is:',a)    

