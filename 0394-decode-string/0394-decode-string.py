
class Solution:
    def decodeString(self, s: str) -> str:
        num_stack = []
        str_stack = []
        current = ""
        k = 0
        for i in s:
            if i.isdigit():
                k = k * 10 + int(i)
            elif i == "[":
                num_stack.append(k)
                str_stack.append(current)
                current = ""
                k = 0
            elif i == "]":
                repeat = num_stack.pop()
                previous = str_stack.pop()

                current = previous + current * repeat
            else:
                current += i
        return current
