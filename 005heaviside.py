import sympy
t=sympy.symbols("t",real=True)
x=sympy.Heaviside(t+2)-sympy.Heaviside(t-2)
y=x.subs(t,2*t)
sympy.plot(x)
sympy.plot(y)
