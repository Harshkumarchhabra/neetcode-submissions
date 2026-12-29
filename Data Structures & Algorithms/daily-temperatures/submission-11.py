class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        result=[0]*len(temperatures)
        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][1]:
                stackI,stackT=stack.pop()
                result[stackI]=(i-stackI)
            # else:
            stack.append((i,temperatures[i]))
        return result