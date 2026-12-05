class Solution:
    def compress(self, chars: list[str]) -> int:
        count = 1
        idx = 0
        for i in range(1,len(chars)):
            if chars[i]==chars[i-1]:
                count += 1
            else:
                if count != 1:
                    for digit in str(count):
                        idx += 1
                        chars[idx] = digit
                idx += 1
                chars[idx] = chars[i]
                count = 1
    #for the last index
        if count != 1:
            for digit in str(count):
                idx += 1
                chars[idx] = digit
        return idx + 1
