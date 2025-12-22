def ismatching(a,b):
    if (a == '(' and b == ')') or (a == '{' and b == '}') or (a == '[' and b == ']'):
        return True
    else:
        return False

def isbalanced(expr):
    stack=[]
    for x in expr:
        if x in ('(','{','['):
            stack.append(x)
        elif x in (')','}',']'):
            if not stack:
                return False
            elif ismatching(stack[-1],x) == False:

                return False
            else:
                stack.pop()

    if stack:
        return False
    else:
        return True


if __name__ == '__main__':

    expr= "[{1+2}+3"
    print(isbalanced(expr))


