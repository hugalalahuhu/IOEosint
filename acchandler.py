def sepno(no):
    i=0
    while (no[i].isdigit() or no[i]=='-'):
        i+=1
        if(i==len(no)):
            break
    return i;
def separate(arr,m):
    first="" 
    for i in range(1,sepno(arr[m])+1):
        first+=arr[m][i-1]
    if (arr[m][sepno(arr[m]):]!=""):
        arr.insert(m+1,arr[m][sepno(arr[m]):])
    # print(first)
    arr[m]= first
    print(f"changed{arr}")
    return arr
def findnos(ara):
    i=0
    while 1:
        i+=1
        if(ara[i]=="Male" or ara[i]=="Female"):
            break
    return i
print(findnos(['2083-1575', 'Unika', 'Shrestha', 'Female', 'Gorkha', '1814']))