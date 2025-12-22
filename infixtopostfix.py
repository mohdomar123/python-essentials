def prec(c):

    if c == '^':
        return 3
    elif c == '/' or c == '*':
        return 2
    elif c == '+' or c == '-':
        return 1
    else:
        return -1

def isRightAssociative(c):
    return '^'

def infixtopostfix(s):
    st=[]
    res=[]

    for c in s:
        if ('a'<=c<='z') or ('A'<=c <= 'Z') or ('0'<=c<='9'):
            res.append(c)
        elif c == '(':
            st.append('(')
        elif c == ')':
            while st and st[-1]!='(':
                res.append(st.pop())
            st.pop()
        else:
            while st and st[-1]!='(' and (prec(st[-1]) > prec(c)) or (prec(st[-1]) == prec(c)) and not isRightAssociative(c):
                res.append(st.pop())
                st.append(c)

    while st:
        res.append(st.pop())

    return ".join(res)"
