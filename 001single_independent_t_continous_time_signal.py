import sympy
t=sympy.symbols("t",real=True)
x=sympy.cos(t)
sympy.plot(x,(t,0,2*sympy.pi))
y=sympy.exp(-t)
sympy.plot(y,(t,0,10))
