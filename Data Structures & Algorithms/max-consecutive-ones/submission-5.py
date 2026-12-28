class Solution:
    def findMaxConsecutiveOnes(self, nums):

        count = []    #tells the position of the zero number in list
        count2 = []
        zero_num = 0

        for i, num in enumerate(nums):
            if num != 1:
                zero_num += 1
                count.append(i+1)
            elif num == 1:
                count2.append(i+1)


        if zero_num == 1:
            if count[0] <= 3:
                number = len(nums) - int(count[0])
            elif count[0] > 3:
                number = count[0] - 1
    
        elif zero_num > 1:
            number = 1
            for i, num in enumerate(count2):
                if i == 0:
                    continue
                if i != 0:
                    if zero_num == len(nums):
                        number = 0
                        break
                    elif zero_num == (len(nums) -1):
                        number =1
                        break
                    difference = count2[i] - count2[i - 1]
                    if difference  == 1:
                        number += 1
                    elif difference > 1:
                        number += 0

        elif zero_num == 0:
            number = len(nums)

        return number 