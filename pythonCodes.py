# Reverse a string

# name=input("Enter the name:")
# arr = list(name)
# l = 0
# r = len(arr)-1
# while l<r:
#     arr[l],arr[r]=arr[r],arr[l]
#     l+=1
#     r-=1
# print(arr)


#prefix sum
# def prefixSum(nums):
#     if not nums:
#         return []
#     result = [nums[0]]
#     for i in range(1,len(nums)):
#         result.append(result[i-1]+ nums[i])
#     return result

# print(prefixSum([1,2,3,4,5]))


#twoSum
# def twoSum(nums,target):
#     prevMap={}
#     for i,n in enumerate(nums):
#         diff = target - n
#         if diff in prevMap:
#             return [prevMap[diff],i]
#         prevMap[n]= i
#     return
# print(twoSum([2,7,11,15],9))

# from collections import Counter

# def isAnagram(s,t):
#     return Counter(s) == Counter(t)
# print(isAnagram("listen","silent"))

    #Alternate method without libraries

# def isAnagrams(s,t):
#     if len(s) != len(t):
#         return False
    
#     count = {}

#     for ch in s:
#         count[ch] = count.get(ch,0)+1

#     for ch in t:
#         if ch not in count:
#             return False
#         count[ch] -=1

#         if count[ch] <0:
#             return False
#     return True
# print(isAnagrams("listen","silent"))    


# length of the longest substring
# def lengthOfTheLongestSubstring(s):
#     charset = set()

#     left = 0
#     res = 0

#     for right in range(len(s)):
#         while s[right] in charset:
#             charset.remove(s[left])
#             left +=1

#         charset.add(s[right])
#         res = max(res,right-left+1)

#     return res

# print(lengthOfTheLongestSubstring("home"))

# contains duplicate

# def containsDuplicate(nums):
#     emptySet = set()

#     for num in nums:
#         if num in emptySet:
#             return True
        
#         emptySet.add(num)
#     return False
# print (containsDuplicate([1,2,3,4]))

# if a word is palindrome or not

# def isPalindrome(s):
#     left = 0
#     right = len(s) - 1
#     while left < right:
#         while left < right and not s[left].isalnum():
#             left +=1
#         while left < right and not s[right].isalnum():
#             right -=1
#         if s[left].lower() != s[right].lower():
#             return False
#         left +=1
#         right -=1
#     return True
# print(isPalindrome("adam"))


# tree simple code

class treeNode:
    def __init__(self,val):
        self.val = val
        self.right = None
        self.left = None


root = treeNode(1)
root.left = treeNode(2)
root.right = treeNode(3)
root.left.left = treeNode(4)
root.right.right = treeNode(5)


def print_tree(node, level=0, prefix="Root: "):

    if node is not None:

        print(" " * (level * 4) + prefix + str(node.val))

        print_tree(node.left, level + 1, "L--- ")

        print_tree(node.right, level + 1, "R--- ")

print_tree(root)