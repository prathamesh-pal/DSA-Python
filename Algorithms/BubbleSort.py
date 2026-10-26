nums = [5,8,1,6,9,2,4]

i = len(nums)-1

while i > 0:
    for j in range(i):
        if nums[j] > nums[j+1]:
            nums[j], nums[j+1] = nums[j+1], nums[j]
    i -= 1    

print(nums)

"Time (average/worst) = (O(n^2))"
"Time (best, as written) = (O(n^2)"
"Space	(O(1)  auxiliary space"