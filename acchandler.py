def sepno(no):
    i=0
    if(no[0].isdigit()):
        while (no[i].isdigit() or no[i]=='-'):
            i+=1
            if(i==len(no)):
                return "no"
                break
    else:
        while (no[i].isalpha() or no[i]==' '):
            i+=1
            if(i==len(no)):
                break  
    return i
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
        if(i==len(ara)):
            print(ara)
            break
        if(ara[i]=="Male" or ara[i]=="Female"):
            break
    print(f"changed{ara}")   
    ara=[ara[0]]+[' '.join(ara[1:-(len(ara)-i)])]+ara[i:]
    return ara
def joints(arrray,m,n):
    arrray=arrray[:(m)]+[' '.join(arrray[m:(len(arrray)-1)])]+arrray[(n):]
    return arrray

print(joints(['2083-4732', 'Aayush Poudel', 'Male', 'Nawalparasi east', '6710'],3,4))