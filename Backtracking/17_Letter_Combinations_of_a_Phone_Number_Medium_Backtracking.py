class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        res = []
        def bt(path,idx):
            if idx== len(digits):
                res.append(path)
                return
            for i in phone[digits[idx]]:
                bt(path+i,idx+1)
        bt("",0)
        return res
