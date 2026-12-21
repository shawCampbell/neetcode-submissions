class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        oper = {
            "+": lambda x, y: int(x)+int(y),
            "-": lambda x, y: int(x)-int(y),
            "*": lambda x, y: int(x)*int(y),
            "/": lambda x, y: int(float(x)/float(y))
        }

        if len(tokens) == 1:
            return int(tokens[0])

        stack = []
        for t in tokens:
            if t in oper:
                n1, n2 = stack.pop(), stack.pop()
                stack.append(oper[t](n2, n1))
            else:
                stack.append(t)
        return int(stack[0])
