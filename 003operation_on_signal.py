import sympy
t=sympy.symbols("t",real=True)
x=2*sympy.cos(t)+1+t*0.2
sympy.plot(x)
