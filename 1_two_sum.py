class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        graph_nums = {}

        for i, num in enumerate(nums):
            complement = target - num

            if(num in graph_nums):
                return [i, graph_nums[num]]

            graph_nums[complement] = i