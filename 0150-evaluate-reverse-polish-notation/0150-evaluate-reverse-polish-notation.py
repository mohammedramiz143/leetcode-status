class Solution:
    def evalRPN(self, tokens):
        s=[]
        for i in tokens:
            if i in '+-*/':
                b,a=int(s.pop()),int(s.pop())
                s.append(int(a/b) if i=='/' else
                         a+b if i=='+' else
                         a-b if i=='-' else a*b)
            else:
                s.append(int(i))
        return s[-1]
        