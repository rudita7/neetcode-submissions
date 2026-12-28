class Solution:

    def encode(self, strs):
        encoded_string = "|".join(strs)
        return encoded_string

    def decode(self, s):
        decoded_string = s.split("|")
        return decoded_string


solution = Solution()
encoded_string = solution.encode([""])
solution.decode(encoded_string)
