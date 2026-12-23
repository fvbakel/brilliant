from sympy import symbols, Eq, solve, Symbol

def example_1():
    x, y = symbols('x,y')

    eq1 = Eq((x+y),1)
    print(eq1)
    eq2 = Eq((x-y),1)
    print(eq2)
    solution = solve((eq1,eq2),(x,y))
    print(solution)

def example_2():
    x, y, a, b = symbols('x,y,a,b')

    eq1 = Eq((x+y),1)
    print(eq1)
    eq2 = Eq((x-y),1)
    print(eq2)
    eq3 = Eq((a-b),1)
    print(eq3)
    solution = solve((eq1,eq2,eq3),(x,y))
    print(solution)
    solution = solve((eq1,eq2,eq3),(x,y,a,b))
    print(solution)

def example_3():
    x, y = symbols('Xx,Xy')

    eq1 = Eq((x+y),1)
    print(eq1)
    eq2 = Eq((x-y),1)
    print(eq2)
    solution = solve((eq1,eq2),(x,y))
    print(solution)

def example_4():
    syms = symbols('Xx,Xy')
    print(syms)
    print(type(syms))
    print(type(syms[0]))
    b = Symbol('b')
    

    eq1 = Eq((syms[0]+syms[1]),1)
    print(eq1)
    eq2 = Eq((syms[0]-syms[1]),1)
    print(eq2)
    solution = solve((eq1,eq2),syms)
    print(solution)
    print(type(solution))
    print(solution[syms[0]])

example_4()