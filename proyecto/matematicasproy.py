import numpy as np


# # ******************************************************************
# # 1ER APARTADO
# # ******************************************************************

def my_jacobi(A,b): 
    N=len(b)
    max_iter=0
    X1,X2=np.zeros(N),np.zeros(N)
    Lu = np.zeros((N,N))
    Lu[:,:]= A[:,]
    for i in range(N):
        Lu[i,i]=0
        R= b - np.matmul(Lu,X1)
    for i in range(N):
        X2[i]=R[i]/ A[i,i]

    while np.linalg.norm(X2 - X1) > 1e-10 or max_iter<100:
        max_iter += 1
        X1 = X2.copy()          
        R = b - np.matmul(Lu, X1)
        for i in range(N):
            X2[i] = R[i] / A[i, i]
    return X2


def My_gauss_seidel(A,b):
    N=len(b)
    X1,X2=np.zeros(N),np.zeros(N)
    R=np.zeros(N)
    U=np.zeros((N,N))
    U[:,:]= A[:,]
    for i in range(N):
        U[i,:i+1]=0
    R = b - np.dot(U, X1)
    for i in range(N):
         X2[i] = (R[i] - np.dot(A[i, :i], X2[:i])) / A[i, i]    
    while np.linalg.norm(X2 - X1) >= 1e-10:
        X1 = X2.copy()
        R = b - np.dot(U, X1)
        for i in range(N):
             X2[i] = (R[i] - np.dot(A[i, :i], X2[:i])) / A[i, i]
    return X2
    

def my_Gauss(A,b):
    N = len(b)
    x = np.zeros(N)
    for i in range (0,N):
        for k in range (i+1,N):
            c=A[k,i]/A[i,i]
            A[k,:]=A[k,:]-c*A[i,:]
            b[k]=b[k]-b[i]*c
    for i in range(N-1, -1, -1):
        x[i]= (b[i] - np.dot(A[i,i+1:],x[i+1:])) / A[i,i]
    return x
def my_LU(A,b):
    N=len(b)
    L=np.zeros((N,N))
    U=np.zeros((N,N))
    for i in range(N):
        L[i,i]=1 #Todos los elementos de la diagonal de L son 1
        for j in range(i,N): #No es necesario recorrer toda la matriz, solo la triangular superior
            U[i,j]=A[i,j]-np.dot(L[i,:i],U[:i,j]) #Construyo la matriz U, que es la triangular superior
        for j in range(i+1,N): #Es i+1, porque la diagonal de L (i,i) es 1, y no necesito recorrerla
            L[j,i]=(A[j,i]-np.dot(L[j,:i],U[:i,i]))/U[i,i] # Construyo la matriz L, que es la triangular inferior
    # Ya he construido L y U, ahora resuelvo Ly=b y luego Ux=y
    y=np.zeros(N) #Resuelvo Ly=b, donde L es la matriz triangular inferior y b es el vector de cargas
    for i in range(N):
        y[i]=b[i]-np.dot(L[i,:i],y[:i])
    x=np.zeros(N) #Resuelvo Ux=y, donde U es la matriz triangular superior y y es el vector resultante de Ly=b
    for i in range(N-1,-1,-1):
        x[i]=(y[i]-np.dot(U[i,i+1:],x[i+1:]))/U[i,i]
    return x


# # ******************************************************************
# # 2DO APARTADO
# # ******************************************************************

def my_linear_regression(a,B):
    a_transposed = np.array([a**n for n in range(0,2)])
    a = np.transpose(a_transposed)
    matriz_tranformada = np.matmul(a_transposed, a)
    vector_tranformado = np.matmul(a_transposed, B)
    resultados = my_Gauss(matriz_tranformada, vector_tranformado)
    ecuación = f"F= {resultados[1]}*V +{resultados[0]}"
    return resultados[0], resultados[1]


# # ******************************************************************
# # 3ER APARTADO
# # ******************************************************************
# Interpolación de Lagrange
def my_polinomio_lagrange(i,x,xn):
    N=len(xn)
    num=1.0
    den=1.0
    for j in range(N):
        if i!=j:
            num*=(x-xn[j])
            den*=(xn[i]-xn[j])
    return num/den
def my_interpolacion(x, xn, yn):
    return np.sum([yn[i] * my_polinomio_lagrange(i, x, xn) for i in range(len(yn))], axis=0)

# # ******************************************************************
# # 4TO APARTADO
# # ******************************************************************


def my_newton(f,dfdx,X0):
    X1=X0
    dx=1
    while abs(dx) > 1e-10:
        dx = - (f(X1) / dfdx(X1))
        X2 =  X1  +  dx
        X1 = X2
    return X1


def my_bisection(f,a,b):
    X1,X2= a,b
    n_iter=0
    while X2-X1> 1e-10 or n_iter<100:
        n_iter+=1
        Xm= (X1+X2)/2
        if f(Xm)*f(X2)>=0:
            X2=Xm
        else:
            X1=Xm
    
    return (X1+X2)/2

def my_secant(f,X1,X0):
    n_iter=0
    while abs(X1-X0)> 1e-10 or n_iter<100:
        if f(X0) - f(X1) == 0:
            break
        n_iter+=1
        X2 = X1 -((f(X1)*(X0-X1))/(f(X0)-f(X1)))
        X0=X1
        X1=X2
    return X2
# # ******************************************************************
# # 5TO APARTADO
# # ******************************************************************


#  Se trata de la derivada de la interpolación cuadrática.
def my_derivada_centrada(t, v):
    N = len(v)
    a = np.zeros(N)
    
    # 1. Primer punto (i = 0)
    a[0] = (-3*v[0] + 4*v[1] - v[2]) / (t[2] - t[0])   #Derivada adelantada 
    
    # 2. Puntos del medio (desde i = 1 hasta N - 2)
    for i in range(1, N - 1):
        a[i] = (v[i+1] - v[i-1]) / (t[i+1] - t[i-1])   #Derivada centrada
        
    # 3. Último punto (i = N - 1)
    a[N - 1] = (3*v[N - 1] - 4*v[N - 2] + v[N - 3]) / (t[N - 1] - t[N - 3]) # Derivada atrasada
    
    return a

# # ******************************************************************
# # 6TO APARTADO
# # ******************************************************************
# INTEGRACIÓN TRAPEZOIDAL (IMPONIENDO UN DIFERENCIAL DE DOMINIO EQUIDISTANTE CON np.linspace)
def trapezoid_integral(valores, dominio):
    diferencial = dominio[1] - dominio[0]
    return (diferencial / 2) * (valores[0] + 2 * sum(valores[1:-1]) + valores[-1])

# INTEGRACIÓN TRAPEZOIDAL (IMPONIENDO UN DIFERENCIAL DE DOMINIO EQUIDISTANTE CON my_linspace)
from numpy import array
def my_linspace(a,b,n):
    n=int(n)
    diferencial= (b-a)/n
    results = array([a+i*diferencial for i in range(n+1)])
    return results
def trapezoid_integral_mylinspace(f,a,b,n):
    dominio=my_linspace(a,b,n)
    valores=f(dominio)
    diferencial = dominio[1] - dominio[0]
    return (diferencial / 2) * (valores[0] + 2 * sum(valores[1:-1]) + valores[-1])


# INTEGRACIÓN DE SIMPSON

def my_simpson(f,a,b,N):
    if N%2 !=0 :
        raise ValueError("N debe ser par para el método de Simpson.")
    x = np.linspace(a, b, N + 1)
    y = f(x)
    h = (b - a) / N
    
    return (h / 3.0) * (y[0] + 4.0 * np.sum(y[1:-1:2]) + 2.0 * np.sum(y[2:-2:2]) + y[-1])
