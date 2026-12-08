class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        stack = deque()
        hashMap = { ")": "(", "}":"{", "]":"[" }
        for i in s:
            if i == "[" or i == "{" or i == "(":
                stack.append(i)
            if i == "]" or i == "}" or i == ")":
                c = hashMap.get(i)
                if len(stack) != 0:
                    d = stack.pop()
                else:
                    return False
                if c != d:
                    return False 
        if len(stack) != 0:
            return False 
        return True