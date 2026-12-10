class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos ={        }
        for i in range(len(nums)):
            pos[nums[i]]= i

        for old, new in operations :
            id = pos [old]
            nums[id]=new
            pos[new]= id 
            del pos[old]

        return nums
        
