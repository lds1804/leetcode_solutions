class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        left = 0
        right = len(s) - 1

        if(s == s[::-1]):
            return True


        while (left < right):

            if(s[left] != s[right]):

                #remove left, the right+1 gives us until the right element
                option1 = s[left + 1 : right + 1]

                #remove right, right index excludes right
                option2 = s[left: right]

                #checks substring, if not palindrome returns false
                if(option1 == option1[::-1] or option2 == option2[::-1]):
                    return True
                else:
                    return False
            
            left  += 1
            right -= 1

        return False