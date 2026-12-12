class Solution:
    def threeSum(self, sorts: List[int]) -> List[List[int]]:
        sorts = sorted(sorts)
        ans = []
        for i in range(len(sorts)-2):
            if i > 0 and sorts[i] == sorts[i-1]:
                continue 
            n1 = sorts[i]
            target = -(n1)
            left = i+1
            right = len(sorts)-1

            while left < right :
                if sorts[left] + sorts[right] == target:
                    ans.append([n1,sorts[left], sorts[right]])
                    left +=1
                    right -=1
                    while left < right and sorts[left] == sorts[left -1]:
                        left +=1
                    while left < right and sorts[right] == sorts[right+1]:
                        right -=1
                elif sorts[left] + sorts[right] > target:
                    right -=1
                elif sorts[left] + sorts[right] < target:
                    left +=1
                
        return ans