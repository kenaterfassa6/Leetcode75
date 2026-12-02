class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        def gcd(num1,num2):
            gcd = []
            i = 1
            while i<=num1 and i<=num2:
                if num1%i==0 and num2%i==0:
                    gcd.append(i)
                i+=1
            return gcd[-1]
        idx = gcd(len(str1),len(str2))
        store = str1[0:idx]
        for i in range(0,len(str1),idx):
            if store == str1[i:i+idx]:
                continue
            else:
                return ""
        for j in range(0,len(str2),idx):
             if store == str2[j:j+idx]:
                continue
             else:
                return ""
        return store
