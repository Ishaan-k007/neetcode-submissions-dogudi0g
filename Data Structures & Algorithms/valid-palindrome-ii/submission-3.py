class Solution:
    def validPalindrome(self, s: str) -> bool:
        # go through and delete one letter from each string and check if it a palindeom

        if s == s[::-1]:
            return True
            
        def is_palindrome(check_string):
            return check_string == check_string[::-1]
        

        for i in range(len(s)):
            first_half = s[:i]
            second_half = s[i+1:]
            check_string = "".join([first_half,second_half])
            if is_palindrome(check_string):
                return True
        
        return False

        