# My solution: The amount of water stored at point i is: min(right, left) - height[i] where left is the highset value on left side of i (similarly for right), but the water is stored only if this value is positive, otherwise nothing is stored.
# S, I create matrices left and right that measure the maximum value of left and right for each point. Then calculate the water stored in point i and sum the valuie for all i 

class Solution:
    def trap(self, height: List[int]) -> int:
        
        left = [0]
        for i in range(1, len(height)):
            left.append(max(left[-1], height[i - 1]))
        right = [0]
        for i in range(len(height) - 1):
            right.append(max(right[-1] , height[-i -1]))
        right = right[: : -1] 
        res = 0
        for i in range(len(height)):
            res += (max(min(left[i], right[i]) - height[i], 0))
            
        return res