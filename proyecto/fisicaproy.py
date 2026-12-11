import numpy as np
import matplotlib.pyplot as plt
from matematicasproy import (
    my_Gauss,
    my_LU,
    my_jacobi,
    My_gauss_seidel,
    my_linear_regression, 
    my_interpolacion,
    my_newton,
    my_secant,
    my_bisection,
    my_derivada_centrada,
    trapezoid_integral_mylinspace,
    trapezoid_integral
)

# 1. Calibracion del sensor principal de empuje (Voltaje [V] vs Fuerza [kN])
voltaje_sensor = np.array([0.0, 1.25, 2.45, 3.80, 5.10])
fuerza_real = np.array([0.0, 15.2, 31.0, 48.5, 65.3])

# 2. Reacciones en la plataforma de lanzamiento (Coordenadas apoyos y pesos)
# Matriz de geometria estatica (distancias en m) para el balance de masas
matriz_estatica = np.array([
    [1.0, 1.0, 1.0],      # Suma de fuerzas Z
    [0.0, 1.5, -1.5],     # Momentos en X
    [-2.0, 1.0, 1.0]      # Momentos en Y
])

vector_cargas = np.array([25000.0, 1500.0, -800.0])  # [N, Nm, Nm]

# 3. Datos de Atmosfera Estandar (Altitud [m], Temperatura [K], Presion [Pa])
h_atm = np.array([0, 2000, 4000, 6000, 8000, 10000, 12000, 14000])
T_atm = np.array([288.15, 275.15, 262.15, 249.15, 236.15, 223.15, 216.65, 216.65])
P_atm = np.array([101325, 79501, 61660, 47217, 35651, 26499, 19399, 14170])

# 4. Telemetria de vuelo: Tiempo [s] y Velocidad [m/s]
t_vuelo = np.linspace(0, 60, 1200)  # Muestreo a 20 Hz

# (Perfil simulado de velocidad de un cohete)
v_vuelo = 800 * np.sin(np.pi * t_vuelo / 60) * np.exp(-0.02 * t_vuelo)

#---------------------------------------------------------------------------------------
# APARTADO 1 - BALANCE DE MASAS (sistema lineal)
#----------------------------------------------------------------------------------------
#print("El numero de condicion de la matriz es:", np.linalg.cond(matriz_estatica))  # Condición de la matriz, si es > 1e10, el sistema es mal condicionado y puede dar errores numéricos

def fuerza_reaccion_apoyos():
    return my_Gauss(matriz_estatica, vector_cargas)

print("La fuerza de reaccion en cada apoyo es:",fuerza_reaccion_apoyos(), "N")

# #El resto de metodos estan comentados, ya que no los hemos utilizado parala resolucion fisica
# #print("La fuerza de reaccion en cada apoyo es:",(my_LU(matriz_estatica, vector_cargas)), "N")
# #print("La fuerza de reaccion en cada apoyo es:",(my_jacobi(matriz_estatica, vector_cargas)), "N")
# #print("La fuerza de reaccion en cada apoyo es:",(My_gauss_seidel(matriz_estatica, vector_cargas)), "N")

#VALIDACION FISICA: La distribucion de fuerzas es coherente con el peso y la masa de una sonda.

#---------------------------------------------------------------------------------------
# APARTADO 2 - CALIBRACIÓN DEL MOTOR (regresión lineal)
#----------------------------------------------------------------------------------------

def ecuacion_ajuste_empuje_voltaje():
    c, m = my_linear_regression(voltaje_sensor, fuerza_real)
    ecuacion = f"F = {m:.2f}·v + {c:.2f}"
    return ecuacion

def coef_ajuste_empuje_voltaje():
    return my_linear_regression(voltaje_sensor, fuerza_real)

print("La ecuación de la recta de ajuste del voltaje emitido por el sensor piezoelectrico traducido a empuje es:", ecuacion_ajuste_empuje_voltaje())
#print("Los coeficientes de la recta de ajuste del voltaje emitido por el sensor piezoelectrico traducido a empuje son:", coef_ajuste_empuje_voltaje())

#VALIDACION FISICA: Empuje coherente con el emitido por el motor, la ordenada en el origen negativa responde al error de ajuste por la regresión lineal.

#---------------------------------------------------------------------------------------
#APARTADO 3 - PERFIL ATMOSFERICO (Interpolacion 1D)
#----------------------------------------------------------------------------------------

def h(t):
    return 300*t

def Temp(t):
    alt= np.clip(h(t), h_atm[0], h_atm[-1] ) # clip , limita el intervalo, que es necesario porque la funcion h(t) 
                                             #da alturas que se salen del rango de datos de h_atm, y lagrange da valores absurdos
    return my_interpolacion(alt, h_atm, T_atm)

def Temp_tiempo():
    return np.round(Temp(t_vuelo),2)

print("La temperatura a lo largo del tiempo de vuelo es:", Temp_tiempo(), "K")

#VALIDACION FISICA: El cambio de troposfera a baja estratosfera estabiliza la temperatura, lo que es consistente con los resultados de la interpolación (constante a partir de los 11000 metros)

#----------------------------------------------------------------------------------------
#APARTADO 4 - BUSQUEDA DEL REGIMEN TRANSONICO (Sistema no lineal)
#----------------------------------------------------------------------------------------

def v(t):
    return 800 * np.sin(np.pi * t / 60) * np.exp(-0.02 * t)
def a(t):
    gamma = 1.4
    R = 287
    return np.sqrt(gamma*R*Temp(t))
def M(t):
    return v(t)/a(t)
def f(t): #Creamos esta funcion para poder usar los sistemas no lineales y clacular sus raices
    return M(t)-1.2 
def df(t):
    h=1e-5
    return (f(t+h)-f(t-h))/(2*h) 

def instante_numero_critico_Mach():
    return my_newton(f, df, 8.5)

print("El tiempo en el que el cohete alcanza el numero critico de Mach = 1.2 es:", f"{instante_numero_critico_Mach():.2f}", "s") 

# #El resto de metodos estan comentados, ya que no los hemos utilizado parala resolucion fisica
#print("El tiempo en el que el cohete alcanza el numero critico de Mach = 1.2 es:", f"{my_secant(f, 0, 10):.2f}", "s")
#print("El tiempo en el que el cohete alcanza el numero critico de Mach = 1.2 es:", f"{my_bisection(f, 10, 20):.2f}", "s")

#VALIDACION FISICA: tiempo de vuelo suficiente para alcanzar una velocidad de Mach 1.2, todavía durante el ascenso y nuevamente en el descenso. 
# Se toma el primer tiempo para conocer el tiempo inicial de llegada a ese Mach, entrando en régimen transónico

#----------------------------------------------------------------------------------------
#APARTADO 5 - ACELEROMETRO VIRTUAL (Dervacion numerica)
#----------------------------------------------------------------------------------------

def aceleracion_longitudinal():
    return np.round(my_derivada_centrada(t_vuelo, v_vuelo),3)
def aceleracion_longitudinal_lagrange():
    return np.round(my_interpolacion(30,v_vuelo, t_vuelo ),3)

print("La aceleracion logitudonal en su tiempo de vuelo es:", aceleracion_longitudinal(), "m/s²")
# #print("La aceleracion logitudonal en su tiempo de vuelo es:", aceleracion_longitudinal_lagrange(), "m/s²") #No usar porque Lagrange con muchos puntos es inestable, avisa de overflow, valores muy altos

#VALIDACION FISICA: se permite obtener una aceleración variable, consistente con el ascenso y descenso de la sonda en magnitud y signo. 
# El empleo de la derivación de lagrange da error, ya que es inestable al usarse muchos puntos

#----------------------------------------------------------------------------------------
#APARTADO 6 - ALTITUD APOGEO (Integracion numerica)
#----------------------------------------------------------------------------------------

def altitud_apogeo():
    return trapezoid_integral(v_vuelo, t_vuelo)
def altitud_apogeo_mylinspace():
    return trapezoid_integral_mylinspace(v, 0, 60, 1199) # Es 1199 poruqe en la funcion de my_linspace necesita el numero de intervalos que es n-1 , siendo n el numero de nodos
 
print("La altitud de apogeo del cohete es:", f"{altitud_apogeo_mylinspace():.2f}", "m") # Necesita una funcion y v_vuelo es un vector, hay que usarla funcion v(t) definida en el apartado 4
#print("La altitud de apogeo del cohete es:", f"{altitud_apogeo():.2f}", "m")

#VALIDACION FISICA: La altitud apogeo es consistente con un tiempo de vuelo suuficiente para haber completado el ascenso. Esta altitud se encuentra entre las dos raíces de Mach 1.2, lo que reafirma la interpretación física
