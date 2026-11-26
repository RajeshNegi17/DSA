class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n < 10:
            return False
        countdown = 10

        while n>=0:
            n = n - countdown
            if countdown % 2 == 0:
                if n < 0:
                    return False
                    break
            else :
                if n < 0:
                    return True
                    break
            countdown -= 1
        return True
                
            
