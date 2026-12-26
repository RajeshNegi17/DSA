class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        result = []
        freq = {}
        for bulb in bulbs:
            freq[bulb] = freq.get(bulb,0)+1
        
        for bulb,count in freq.items():
            if count % 2 == 1:
                result.append(bulb)
        result = sorted(result)
        return result

