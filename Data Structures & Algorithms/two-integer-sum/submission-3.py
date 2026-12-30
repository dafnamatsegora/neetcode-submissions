class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # use a hash map and map the value to the index
        # dont need to initialize the hashmap, can update as we go
        prevMap = {} # value : index

        for i, n in enumerate(nums):
            diff = target - n 
            if diff in prevMap:
                return [prevMap[diff], i]
            prevMap[n] = i
        
            

