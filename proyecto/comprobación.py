import numpy as np
import matematicasproy as mp
import scipy.integrate as sp

A_test = np.array([
    [10.0, -1.0,  2.0],
    [-1.0, 11.0, -1.0],
    [ 2.0, -1.0, 10.0]
])
b_test = np.array([6.0, 25.0, -11.0])

# *******************************************************
# APARTADO UNO
# *******************************************************
# Solución que ofrece NumPy
sol_numpy= np.linalg.solve(A_test, b_test)  

# Nuestra función
sol_gauss=mp.my_Gauss(A_test.copy(), b_test.copy())
sol_seidel= mp.My_gauss_seidel(A_test.copy(), b_test.copy()) #Ponemos (.) ya que no ponerlo sería tomar un reiesgo ya que dentro de las funciones se sobre escribe la matriz
sol_jacobi= mp.my_jacobi(A_test.copy(), b_test.copy())
sol_LU=mp.my_LU(A_test.copy(), b_test.copy())

print(f"Sol de NumPy:{sol_numpy} ")
print(f"\nSol de Gauss : {sol_gauss}")
print(f"\n Sol de Seidel : {sol_seidel}")
print(f"\nSol de Jacobi : {sol_jacobi}")
print(f"\nSol de LU : {sol_LU}")



print("\n¿Coinciden con NumPy?")
print("Gauss:       ", np.allclose(sol_numpy, sol_gauss))
print("Gauss-Seidel:", np.allclose(sol_numpy, sol_seidel))
print("Jacobi:      ", np.allclose(sol_numpy, sol_jacobi))
print("LU:          ", np.allclose(sol_numpy, sol_LU))
# *******************************************************
# APARTADO DOS
# *******************************************************
a_test = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
B_test = np.array([2.0, 5.0, 8.0, 11.0, 14.0])

# Nuestra función
c_mi, m_mi = mp.my_linear_regression(a_test, B_test)

# Función de NumPy
m_numpy, c_numpy = np.polyfit(a_test, B_test, 1)   

print("\n--- Comparación con NumPy ---")
print(f"Mi función: c = {c_mi:.6f}, m = {m_mi:.6f}")
print(f"NumPy:      c = {c_numpy:.6f}, m = {m_numpy:.6f}")
print("¿Coinciden?", np.allclose([c_mi, m_mi], [c_numpy, m_numpy]))

# *******************************************************
# APARTADO TRES
# *******************************************************
xn_test = np.array([0.0, 2.0, 4.0, 6.0])
yn_test = np.array([0.0, 4.0, 8.0, 12.0])

# 2. Vector de puntos intermedios a calcular
x_test = np.array([1.0, 3.0, 5.0])

# 3. Nuestra función 
res_mio   = mp.my_interpolacion(x_test, xn_test, yn_test)
# Función de NumPy
res_numpy = np.interp(x_test, xn_test, yn_test)

print("\n Mi Lagrange :", res_mio)
print("NumPy interp:", res_numpy)
print("¿Coinciden? :", np.allclose(res_mio, res_numpy))

# *******************************************************
# APARTADO CUATRO 
# *******************************************************
def f(x):
    return np.cos(x) - x

def df(x):
    return - np.sin(x) - 1.0

# 1. Nuestras funciones:
res_bis = mp.my_bisection(f, 0.0, 1.0)
res_new = mp.my_newton(f, df, 0.5)
res_sec = mp.my_secant(f, 0.0, 1.0)

# 2. Comprobación SOLO con NumPy:
# Si sustituimos la raíz en f(x), tiene que dar 0 (dentro de la tolerancia)
print("\n f(res_bis) ≈ 0?:", np.isclose(f(res_bis), 0.0))
print("f(res_new) ≈ 0?:", np.isclose(f(res_new), 0.0))
print("f(res_sec) ≈ 0?:", np.isclose(f(res_sec), 0.0))

# Y además, los tres métodos tienen que da lo mismo:
print("¿Dan los tres la misma raíz?:", np.allclose([res_bis, res_new], res_sec))

# *******************************************************
# APARTADO CINCO
# *******************************************************

# Validación de la derivada de la interpolación cuadrática

t_test = np.linspace(0.0, 5.0, 20)
v_test = 2.0 * t_test**3 - 4.0 * t_test**2 + 5.0 * t_test + 1.0  # Función de prueba

# 1. Nuestra función
a_mia = mp.my_derivada_centrada(t_test, v_test)

# 2. Función de NumPy
a_numpy = np.gradient(v_test, t_test, edge_order=2)
# Ponemos edge_order=2 para que la derivada en los extremos sea más precisa (por defecto es 1)
print("\nMi aceleración    :", a_mia[:5])     # Mostramos los 5 primeros para no llenar la pantalla
print("NumPy gradient    :", a_numpy[:5])
print("¿Coinciden todas? :", np.allclose(a_mia, a_numpy))


# *******************************************************
# APARTADO SEIS
# *******************************************************
# VALIDACIÓN DE INTEGRACIÓN NUMÉRICA -----------------------------------------------------
    # DATOS
x=[0.0,0.5,1.0,1.5,2.0,2.5,3.0,3.5,4.0]
y=[1.0,2.25,4.0,6.25,9.0,12.25,16.0,20.25,25.0]
def funcion(x):
    return x**2 + 2*x +1  # FUNCIONES A TESTEAR
res_my_integral=mp.trapezoid_integral(y,x)
res_my_integral_linspace=mp.trapezoid_integral_mylinspace(funcion, 0, 4, 8) #Para que el valor del área sea el mismo el número de intervalos debe ser el mismo del de nodods(Suma de Riemann)
res_numpy_integral=np.trapezoid(y,x)

print("\n Validación integración trapezoidal con datos:", res_my_integral)
print("Validación integral trapezoidal con función y definición:", res_my_integral_linspace) 
print("Validación integral trapezoidal con numpy:", res_numpy_integral)

print ("¿Coinciden los resultados de la integral con datos y con función?:", np.isclose(res_my_integral, res_numpy_integral))

# SIMPSON
# Simpson con función continua f(t) en [0, 10] con N = 100 subintervalos
f_test = lambda t: 3 * t**2 + 2 * t + 1
t_test = np.linspace(0, 10, 101)
v_test = f_test(t_test)

integral_mia   = mp.my_simpson(f_test, 0, 10, 100)   # Nuestra función (f, a, b, N)
integral_numpy = sp.simpson(v_test, x=t_test)        # Función de SciPy (ojo con x=t_test)


print(f"\n Mi integral Simpson:{integral_mia:.6f}")
print("NumPy Simpson:", integral_numpy)
print("¿Coinciden los resultados de la integral con datos y con función?:", np.isclose(integral_mia, integral_numpy))


# VALIDACIÓN DE Linspace ----------------------------------------------------
punto_inicial=0
punto_final=4

res_numpy_linspace=np.linspace(punto_inicial, punto_final, 9)
res_my_linspace=mp.my_linspace(punto_inicial, punto_final,8)

print("\n Validación linspace python: ", res_numpy_linspace)
print("Validación my_linspace: ", res_my_linspace)
# En la función nativa a pyhon se introduce el número de datos que se devuelve en el vector,
# en la función propia se introduce el núemero de "saltos" que realiza.
# (introducir n-1 en la llamada a función siendo n el número de datos que se quiere devolver)

print("¿Coinciden los resultados de linspace y my_linspace?:", np.allclose(res_numpy_linspace, res_my_linspace))

