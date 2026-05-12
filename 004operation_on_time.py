import sympy
t=sympy.symbols("t",real=True)
x=sympy.Heaviside(t)
y=0.5*x.subs(t,t-2)
z=x.subs(t,-t)
w=sympy.cos(t)
v=w.subs(t,1.5*t)
sympy.plot(x)
sympy.plot(y)
sympy.plot(z)
sympy.plot(w)
sympy.plot(v)

# t=numpy.range(-10,10,1)
# def x(t):
#     if t==numpy.rint(t):
#         return 1*numpy.logical_and(t>=-2,t<=2)
#     return 0
# x=numpy.vectorize(x)
# def y(t):
#     return 0.5*x(2*(t-3))
