def namesurcount(ar):
    for i in range(1,len(ar)):
        if(ar[i-1]=='Male' or ar[i-1]=='Female'):
            return i-1
    return ar
class stringe:
    def __init__(self,txt):
        self.txt=txt
    def isCapital(self):
        for i in range(2,len(self.txt)+1):
            print(i)
            if(self.txt[i-1].isupper()):
                return i-1
def clearts(arr):
    for i in range(1,len(arr)):
            if 'Male' in arr[i-1] :
                    arr.insert(i-1,"Male")
                    arr[i]=arr[i][4:]
            if 'Female' in arr[i-1] :
                    arr.insert(i-1,"Female")
                    arr[i]=arr[i][6:]
    return arr
