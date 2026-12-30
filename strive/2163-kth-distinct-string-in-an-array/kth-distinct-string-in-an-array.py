class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        for char in arr:
            freq[char] = freq.get(char,0)+1
        dv = 0
        for string,count in freq.items():
            if count == 1:
                dv += 1
                if dv==k:
                    return string
        return ""