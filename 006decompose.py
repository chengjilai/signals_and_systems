import sympy
t=sympy.symbols("t",real=True)
def decompose(x):
    y=x.subs(t,-t)
    return 0.5*x+0.5*y,0.5*x-0.5*y
x_e,x_o=decompose(sympy.cos(t+sympy.pi/3))
sympy.plot(x_e)
sympy.plot(x_o)
