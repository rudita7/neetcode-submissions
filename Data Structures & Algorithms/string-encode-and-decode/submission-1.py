class Solution:

    def encode(self, strs):
        has_pipe = False
        for str in strs:
            if "|"  in str:
                has_pipe = True
                break
            
        if has_pipe:
                delimiter = ","
        else:
                delimiter = "|"

        encoded_string = delimiter + delimiter.join(strs)
        print(encoded_string)
        return encoded_string

    def decode(self, s):
        decoded_string = s.split(s[0])
        decoded_string.pop(0)
        return decoded_string
