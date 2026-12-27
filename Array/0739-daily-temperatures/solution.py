class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        output = [0] * len(temperatures)
        stack = []
        stack.append(0)
        i = 0
    
        while i < len(temperatures) - 1:
            # While there is an index in stack AND the next day (i + 1) is warmer
            while len(stack) > 0 and temperatures[i + 1] > temperatures[stack[-1]]:
                prev_index = stack.pop()
                output[prev_index] = (i + 1) - prev_index
    
            # Move to the next day and add it to the stack
            i += 1
            stack.append(i)
    
        return output
        
