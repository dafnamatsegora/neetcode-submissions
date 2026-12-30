class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # use a hash map and map the value to the index
        # dont need to initialize the hashmap, can update as we go
        # Separate keys and values with a colon, and pairs with commas (e.g., user = {"name": "Alice", "age": 30})
        prevMap = {} # value : index

        for i, n in enumerate(nums):
            diff = target - n 
            if diff in prevMap:
                return [prevMap[diff], i]
            prevMap[n] = i

            

