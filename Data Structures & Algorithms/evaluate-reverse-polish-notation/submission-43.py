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

        i = 0
        while i < len(tokens):
            if tokens[i] in oper:
                # print(tokens[i-1], tokens[i-2], tokens[i])
                tokens[i] = oper[tokens[i]](tokens[i-2], tokens[i-1])
                del tokens[i-1]
                del tokens[i-2]
                i -= 2
            # print(tokens)
            i += 1
        return tokens[-1]
