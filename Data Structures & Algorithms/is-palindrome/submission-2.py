class Solution:
    def isPalindrome(self, s: str) -> bool:
        news = ""
        for c in s:
            if c.isalnum():
                news += c.lower()

        for i in range(len(news)):
            j = len(news) - i -1

            if (news[i] != news[j]):
                return False

        return True

        
        