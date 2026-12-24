class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        count =result = 0
        for char in s:
            freq[char] = freq.get(char,0) + 1

        count = len(freq)

        if count <= k:
            return 0
            
        else:
            d = count - k
        
        freq = sorted(freq.values())
        result = sum(freq[:d])
        return result