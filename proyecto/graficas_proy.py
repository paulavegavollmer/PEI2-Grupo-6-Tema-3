import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Slider


sliders = []

# NOTA IMPORTANTE: Para poder mostrar las gráficas en la GUI deben importarse desde este fichero, 
# por tanto el comando plt.show() no puede mantenerse. Se ha comentado dicho comando en todos los apartados.
# para consultar la gráfica desde este fichero, descomentar plt.show() y comentar el fig_n= plt.gcf()
# este es el comando que permite guardar la figura e importarla en la GUI
# para poder importar varias figuras se crea una figura nueva para cada apartado, con plt.figure()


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

from matematicasproy import trapezoid_integral
from fisicaproy import(
    fuerza_reaccion_apoyos,
    coef_ajuste_empuje_voltaje,
    Temp, Temp_tiempo,
    f, instante_numero_critico_Mach,
    aceleracion_longitudinal
)

#GRAFICAS CON SLIDERS (excepto ap1) -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# # --------------------------------------------------------------------------------------------
# # APARTADO 1 - BALANCE DE MASAS (sistema lineal) 
# # --------------------------------------------------------------------------------------------
plt.figure()
nombres = ["Apoyo 1", "Apoyo 2", "Apoyo 3"]
valores = fuerza_reaccion_apoyos()[:] #Hay que poner [:] porque my_Gauss devuelve un array y necesito una lista de valores para poder graficar

plt.bar(nombres, valores, color="#D6ABDB") # Hacer grafica de barras 
plt.title("Balance de masas (Sistema lineal)", fontsize=20)
plt.xlabel("Apoyos", fontsize=17,)
plt.ylabel("Fuerza de reacción [N]", fontsize=17,)
plt.tick_params(axis='both', labelsize=14,)

# plt.show()
fig_1 = plt.gcf()

# --------------------------------------------------------------------------------------------
# APARTADO 2 - CALIBRACIÓN DEL MOTOR (regresión lineal)  
# --------------------------------------------------------------------------------------------
plt.figure()
coef = coef_ajuste_empuje_voltaje() # Devuelve los coef de la ecuacion de la recta, siendo coef[0]=c y coef[1]=m(pendiente)

xn = np.linspace(0,5.5,10) # Genera 10 puntos, desde el 0 (voltaje inicial) hasta 5.5 (5.1 es el voltaje final), estos puntos se usan para dibujar la recta
yn = coef[1]*xn + coef[0] # Calcula los valores de la recta de ajuste para cada xn, es decir, para cada valor del voltaje de dato

fig, ax = plt.subplots(figsize=(8,5)) # Crea una ventana(fig) y una "zona de dibujo o ejes" (ax), el tamaño de la fig es (ancho, alto)
plt.subplots_adjust(bottom=0.25) # Deja espacio abajo para colocar el slider, sino se solaparia con la grafica

ax.scatter( voltaje_sensor, fuerza_real, color="red", label="Datos experimentales") # Dibuja los puntos que nos dan como dato

ax.plot( xn, yn, color="#561651", label="Ajuste lineal") # Dibuja la recta calculada por la regresion

punto, = ax.plot( 0, coef[0],'ko', markersize=10 ) # Dibuja inicialmente un círculo negro en el punto de la recta correspondiente al voltaje inicial V=0

texto = ax.text(0.98,0.95,'',transform=ax.transAxes,horizontalalignment='right',verticalalignment='top',
                        bbox=dict(facecolor='white') ) # crea un texto vacio ('')
# dict es que crea un diccionario donde 'facecolor':'white'
# El transform cambia el sistema de cordenadas, ahora en vez de x e y, es izq(0)/derecha(1) o abajo(0)/arriba(1)
# Se usa para que el texto no se mueva con el cambio de ejes x e y

ax.set_title("Calibración del sensor (Regresión lineal)", fontsize=20)
ax.set_xlabel("Voltaje (V)", fontsize=17)
ax.set_ylabel("Fuerza (kN)", fontsize=17)
ax.grid()
ax.legend(fontsize=15)
ax.tick_params(axis='both', labelsize=14)

ax_slider = plt.axes([0.15,0.08,0.7,0.03]) # Crea un espacio para colocar el slider ([ x, y, ancho, alto])

slider = Slider( ax_slider,"Voltaje", min(voltaje_sensor), max(voltaje_sensor), valinit=min(voltaje_sensor))
sliders.append(slider)
# Crea el slider (espacio, etiqueta, valor minimo, valor maximo, valor inicial)

def actualizar(valor, punto=punto, texto=texto, figura=fig, coef=coef): # valor = voltaje

    fuerza = coef[1]*valor + coef[0]  #Calcula la fuerza correspondiente a cada valor de voltaje

    punto.set_data( [valor], [fuerza]) #Mueve el punto negro a la nueva posicion (valor, fuerza)

    texto.set_text(              #Actualiza el texto, dando solo 2 decimales
    f"V = {valor:.2f} V\n"     # \n para que "cambie de linea"
    f"F = {fuerza:.2f} kN" )

    figura.canvas.draw_idle() #Volver a dibujar la ventana porque algo ha cambiado, se han actualizado los datos

slider.on_changed(actualizar) #Cada vez que se mueva el slider, ejecutar la funcion actualizar

#plt.show()
fig_2 = plt.gcf()
# --------------------------------------------------------------------------------------------
# APARTADO 3 - PERFIL ATMOSFERICO (Interpolacion 1D)
# --------------------------------------------------------------------------------------------
# Datos experimentales
t_atm = h_atm / 300 #Como nos dan las altitudes como dato y no los tiempos, calculamos los tiempos a partir de su relacion: h(t)=300*t

# Interpolador
from scipy.interpolate import interp1d
plt.figure()

# Curva suave
t_vuelo = np.linspace(0,60,1200)

# Figura
fig, ax = plt.subplots(figsize=(8,5))
plt.subplots_adjust(bottom=0.25)

# Curva completa
ax.plot(t_vuelo, Temp_tiempo(), color="#561651", label="Interpolación")

ax.scatter(t_atm, T_atm, color="red", label="Datos experimentales")

# Punto móvil
t0 = 0 # tiempo inicial
punto, = ax.plot(t0, Temp(t0), 'ko', markersize=10) #Usamos Temp, porque es para un intastante determinado, no todo t_vuelo

# texto =ax.text( 0.02, 0.95, f"t = {t0:.1f} s\nT = {T(t0):.2f} K", transform=ax.transAxes ) #El texto no esta vacio, porque al abrir la ventana el 
                                                                                              #slider esta en t0, que ya se conoce su Temperatura
texto = ax.text(0.98,0.95,'',transform=ax.transAxes,horizontalalignment='right',verticalalignment='top',
                        bbox=dict(facecolor='white') )
ax.set_xlabel("Tiempo (s)",fontsize=17)
ax.set_ylabel("Temperatura (K)",fontsize=17)
ax.set_title("Perfil atmosférico (Interpolación 1D)",fontsize=17)
ax.grid(True)
ax.legend(fontsize=15)
ax.tick_params(axis='both', labelsize=14)

# Slider
ax_slider = plt.axes([0.15, 0.08, 0.7, 0.03])

slider = Slider( ax=ax_slider, label='Tiempo', valmin=0, valmax=60, valinit=t0 )
sliders.append(slider)

def actualizar(valor, punto=punto, texto=texto, figura=fig, interpolador=Temp): #valor = tiempo

    temp = float(interpolador(valor))

    punto.set_data([valor], [temp])

    texto.set_text( 
    f"t = {valor:.1f} s\n" 
    f"T = {temp:.2f} K" )

    figura.canvas.draw_idle()

slider.on_changed(actualizar)

# plt.show()
fig_3 = plt.gcf()
# -------------------------------------------------------------------------------------------
# APARTADO 4 - BUSQUEDA DEL REGIMEN TRANSONICO (Sistema no lineal) 
# --------------------------------------------------------------------------------------------
plt.figure()
t = np.linspace(0,60,1200)

y = []
for ti in t:
    y.append(f(ti))  #Recorre todos los tiempos y genera una lista con las soluciones de aplicar la funcion f a cada t

t_raiz = instante_numero_critico_Mach() #La t que corta el eje 0, que es la t cuando M = 1.2

fig, ax = plt.subplots(figsize=(8,5))  # igual que en el apratado 2
plt.subplots_adjust(bottom=0.25)

ax.plot(t, y, label='f(t) = M(t) - 1.2', color="#561651") 

ax.axhline( 0, color='red', linestyle='--') #Dibuja una linea hotizontal en t = 0, de color roja y discontinua

ax.plot( t_raiz, 0, 'ro', markersize=8, label='Mach = 1.2')  #Dibuja un punto rojo en el t donde la curva de f(t) corta al eje x (y=0), indicando donde esta la raiz


punto, = ax.plot( 0, f(0), 'ko', markersize=10 ) # Dibuja inicialmente un círculo negro en el punto t=0 y f(0), que es el instante incial

# texto = ax.text( 0.02, 0.95, '', transform=ax.transAxes ) # igual que en el apratado 2
texto = ax.text(0.98,0.95,'',transform=ax.transAxes,horizontalalignment='right',verticalalignment='top',
                        bbox=dict(facecolor='white') )

ax.set_title('Régimen transónico (Sistema no lineal)', fontsize=20)
ax.set_xlabel('Tiempo (s)', fontsize=17)
ax.set_ylabel('f(t)', fontsize=17)
ax.grid()
ax.legend(fontsize=15)
ax.tick_params(axis='both', labelsize=14)

ax_slider = plt.axes([0.15,0.08,0.7,0.03]) # igual que en el apratado 2

slider = Slider( ax_slider, 'Tiempo', 0, 60, valinit=0 ) # igual que en el apratado 2
sliders.append(slider)

def actualizar(valor, punto=punto, texto=texto, figura=fig):  # valor = tiempo (t) # igual que en el apratado 2

    fv = f(valor)

    punto.set_data([valor],[fv])

    texto.set_text(
        f't = {valor:.2f} s\n'
        f'f(t) = {fv:.4f}' )

    figura.canvas.draw_idle()

slider.on_changed(actualizar)

# plt.show()
fig_4 = plt.gcf()
##--------------------------------------------------------------------------------------------
# # APARTADO 5 - ACELEROMETRO VIRTUAL (Dervacion numerica)
##--------------------------------------------------------------------------------------------
plt.figure()
a_long = aceleracion_longitudinal()

#t_acc = t_vuelo[1:-1] # En vez de t_vuelo se usa t_acc porque al calcular solo la derivada centrada, no se calculan los extremos,
#por tanto el vector a_long tiene dos putno menos que t_vuelo, asi los igualamos en longitud

fig, ax = plt.subplots(figsize=(8,5)) # igual que en el apartado 2
plt.subplots_adjust(bottom=0.25)

ax.plot( t_vuelo, a_long, color='#561651', label='Aceleración' )

punto, = ax.plot( t_vuelo[0], a_long[0], 'ko', markersize=10 ) # t_acc[0]=0.5  # igual que en el apartado 2

# texto = ax.text( 0.02, 0.95, '', transform=ax.transAxes ) # igual que en el apartado 2
texto = ax.text(0.98,0.95,'',transform=ax.transAxes,horizontalalignment='right',verticalalignment='top',
                        bbox=dict(facecolor='white') )

ax.set_title('Acelerómetro virtual (Derivación numérica)', fontsize=20)
ax.set_xlabel('Tiempo (s)', fontsize=17)
ax.set_ylabel('Aceleración (m/s²)', fontsize=17)
ax.grid()
ax.legend(fontsize=15)
ax.tick_params(axis='both', labelsize=14)

ax_slider = plt.axes([0.15,0.08,0.7,0.03]) # igual que en el apartado 2

slider = Slider( ax_slider, 'Tiempo', t_vuelo[0], t_vuelo[-1], valinit=t_vuelo[0] ) # t_acc[-1]=59.95 porque hemos quitadoi los extremos de t_vuelo # igual que en el apartado 2
sliders.append(slider)

def actualizar(valor, punto=punto, texto=texto, figura=fig, tiempos=t_vuelo, aceleraciones=a_long): #valor = tiempo (t)

    aceleracion = np.interp( valor, tiempos, aceleraciones ) #Busca cuál sería la aceleración correspondiente al tiempo 
    #seleccionado por el slider interpolando entre los datos calculados, porque con las listas de datos, no se cubren todos los tiempos

    punto.set_data( [valor], [aceleracion] )

    texto.set_text(
        f't = {valor:.2f} s\n'
        f'a = {aceleracion:.2f} m/s²' )

    figura.canvas.draw_idle()

slider.on_changed(actualizar)

# plt.show()
fig_5 = plt.gcf()
##--------------------------------------------------------------------------------------------
# # APARTADO 6 - ALTITUD APOGEO (Integracion numerica)
##--------------------------------------------------------------------------------------------
plt.figure()
fig, ax = plt.subplots(figsize=(8,5)) # igual que en apartado 2
plt.subplots_adjust(bottom=0.25) # igual que en apartado 2

ax.plot( t_vuelo, v_vuelo, color="#561651", label="v(t)" ) # igual que en apartado 2

area = ax.fill_between( [0], [0], alpha=0.3, color="orange" ) # Crea un area vacia, aun no hay datos; alpha es la transparencia

# texto = ax.text( 0.02, 0.95, '', transform=ax.transAxes ) # igual que en apartado 2
texto = ax.text(0.98,0.95,'',transform=ax.transAxes,horizontalalignment='right',verticalalignment='top', bbox=dict(facecolor="white"))

ax.set_title("Altitud apogeo (Integración numérica)", fontsize=20   )
ax.set_xlabel("Tiempo (s)", fontsize=17)
ax.set_ylabel("Velocidad (m/s)", fontsize=17)
ax.grid()
ax.legend(fontsize=15) 
ax.tick_params(axis='both', labelsize=14)

ax_slider = plt.axes([0.15,0.08,0.7,0.03]) # igual que en apartado 2

slider = Slider( ax_slider, "Tiempo", 0, 60, valinit=0 ) # igual que en apartado 2
sliders.append(slider)

def actualizar(valor, texto=texto, figura=fig, eje=ax, tiempos=t_vuelo, velocidades=v_vuelo): # valor = tiempo (t)

    global area # Voy a usar el area (vacia) que he definido antes, fuera de la funcion

    area.remove() # Se van eliminando las areas segun se mueve el slider, para crear las nueva, porque sino se irian amontonando unas encima de otras

    mascara = tiempos <= valor #[True ... True False ... False] Marca con True todos los puntos cuyo tiempo sea menor o igual que el seleccionado 
    #por el slider para poder quedarme solo con esa parte de la curva
    # Aunque la máscara selecciona puntos discretos, t_vuelo tiene 1200 puntos entre 0 y 60 s, así que los puntos están muy juntos (aprox cada 0.05 s). 
    # Por eso el área coloreada llega prácticamente hasta el valor exacto seleccionado con el slider.

    area = eje.fill_between( tiempos[mascara], velocidades[mascara], alpha=0.3, color="orange" ) # Rellena el area hasta los puntos marcados por el slider

    altura = trapezoid_integral( velocidades[mascara], tiempos[mascara] ) #Calcula la altura, integrando entre esos puntos #No usamos la funcion del fichero de fisica porque
    # aqui queremos calcular la integral de todos los puntos hasta el seleccionado, no de todo el t_vuelo, para que se pueda mostrar el area bajo la curva de cada instante que se elija 

    texto.set_text(
        f"t = {valor:.2f} s\n"
        f"Altura = {altura:.2f} m" )

    figura.canvas.draw_idle()

slider.on_changed(actualizar)

# plt.show()
fig_6 = plt.gcf()
