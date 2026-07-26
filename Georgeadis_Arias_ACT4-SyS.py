import tkinter as tk
from tkinter import Menu
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Sistema de Modulación AM — GUI con Tkinter y matplotlib

# -----------------------------
# Parámetros por defecto
# -----------------------------
params = {
    "fs": 10000,
    "duration": 1.0,
    "fm": 20,
    "fc": 200,
    "Am": 1.0,
    "Ac": 1.0,
    "noise": 0.0,
    "attenuation": 1.0,
    "distortion_gain": 2.0,
}

# Variables de señal (se actualizarán)
t = None
mensaje = None
portadora = None
modulada = None


def generar_senales():
    # Genera t, mensaje, portadora y señal modulada AM según params
    global t, mensaje, portadora, modulada
    fs = int(params["fs"])
    duration = float(params["duration"])
    t = np.arange(0, duration, 1 / fs)

    fm = float(params["fm"])             # Frecuencia del mensaje
    fc = float(params["fc"])            # Frecuencia portadora
    Am = float(params["Am"])
    Ac = float(params["Ac"])

    mensaje = Am * np.sin(2 * np.pi * fm * t)
    portadora = Ac * np.cos(2 * np.pi * fc * t)

    modulada = (1 + mensaje) * portadora
    return t, mensaje, portadora, modulada


def fft_spectrum(signal, fs):
    # Calcula la FFT y devuelve frecuencia positiva y magnitud normalizada
    N = len(signal)
    fft = np.fft.fft(signal)
    fft_mag = np.abs(fft) / N
    freq = np.fft.fftfreq(N, 1 / fs)
    # Solo devolver el hemisferio positivo (frecuencias >= 0)
    pos = freq >= 0
    return freq[pos], fft_mag[pos]


def analytic_signal(x):
    # Señal analítica aproximada (Hilbert) usando FFT
    X = np.fft.fft(x)
    N = len(X)
    H = np.zeros(N)
    if N % 2 == 0:
        # caso par: conservar DC y Nyquist, duplicar positivas intermedias
        H[0] = 1
        H[1:N//2] = 2
        H[N//2] = 1
    else:
        # caso impar: conservar DC y duplicar positivas
        H[0] = 1
        H[1:(N+1)//2] = 2
    x_analytic = np.fft.ifft(X * H)
    return x_analytic


# --------------------------------
# Inicializar ventana, marcos y figura antes de las funciones que las usan
# --------------------------------
ventana = tk.Tk()
ventana.title("Georgeadis_Arias_ACT4-SyS")
ventana.geometry("900x700")

# marco de controles
frame_controls = tk.Frame(ventana)
frame_controls.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

# (Logo eliminado por solicitud del usuario)

# marco de gráficos
frame_plots = tk.Frame(ventana)
frame_plots.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

fig = Figure(figsize=(6, 6), dpi=100)
ax_time = fig.add_subplot(211)
ax_spec = fig.add_subplot(212)

canvas = FigureCanvasTkAgg(fig, master=frame_plots)
canvas_widget = canvas.get_tk_widget()
canvas_widget.pack(fill=tk.BOTH, expand=True)


def plot_signals(signal, title_time="Señal", show_message=False, demod=None):
    # Limpiar ejes antes de dibujar
    ax_time.cla()
    ax_spec.cla()
    # Dominio del tiempo: señal proporcionada
    ax_time.plot(t, signal, label=title_time)
    if show_message:
        ax_time.plot(t, mensaje, '--', label='Mensaje (original)')
    if demod is not None:
        ax_time.plot(t, demod, label='Demodulada')
    ax_time.set_title('Dominio del tiempo')
    ax_time.set_xlabel('Tiempo (s)')
    ax_time.set_ylabel('Amplitud')
    ax_time.grid(True)
    ax_time.legend(loc='upper right', fontsize='small')

    # espectro
    fs = int(params['fs'])
    f, mag = fft_spectrum(signal, fs)
    # Mostrar espectro en dB para facilitar la comparación
    ax_spec.plot(f, 20 * np.log10(mag + 1e-12))
    ax_spec.set_title('Espectro (dB)')
    ax_spec.set_xlabel('Frecuencia (Hz)')
    ax_spec.set_ylabel('Magnitud (dB)')
    ax_spec.grid(True)

    fig.tight_layout()
    canvas.draw()


def actualizar_desde_entradas():
    try:
        params['fs'] = int(entry_fs.get())
        params['duration'] = float(entry_duration.get())
        params['fm'] = float(entry_fm.get())
        params['fc'] = float(entry_fc.get())
        params['Am'] = float(entry_Am.get())
        params['Ac'] = float(entry_Ac.get())
        params['noise'] = float(entry_noise.get())
        params['attenuation'] = float(entry_att.get())
        params['distortion_gain'] = float(entry_dist.get())
    except Exception as e:
        print('Error al leer entradas:', e)
        return

    generar_senales()
    plot_signals(modulada, title_time='Señal AM', show_message=False)


# Controles: crear entradas con valores por defecto
lbl_fs = tk.Label(frame_controls, text='fs (Hz)')
lbl_fs.pack(anchor='w')
entry_fs = tk.Entry(frame_controls)
entry_fs.insert(0, str(params['fs']))
entry_fs.pack(fill='x')

lbl_duration = tk.Label(frame_controls, text='Duración (s)')
lbl_duration.pack(anchor='w')
entry_duration = tk.Entry(frame_controls)
entry_duration.insert(0, str(params['duration']))
entry_duration.pack(fill='x')

lbl_fm = tk.Label(frame_controls, text='fm (Hz)')
lbl_fm.pack(anchor='w')
entry_fm = tk.Entry(frame_controls)
entry_fm.insert(0, str(params['fm']))
entry_fm.pack(fill='x')

lbl_fc = tk.Label(frame_controls, text='fc (Hz)')
lbl_fc.pack(anchor='w')
entry_fc = tk.Entry(frame_controls)
entry_fc.insert(0, str(params['fc']))
entry_fc.pack(fill='x')

lbl_Am = tk.Label(frame_controls, text='Amplitud mensaje (Am)')
lbl_Am.pack(anchor='w')
entry_Am = tk.Entry(frame_controls)
entry_Am.insert(0, str(params['Am']))
entry_Am.pack(fill='x')

lbl_Ac = tk.Label(frame_controls, text='Amplitud portadora (Ac)')
lbl_Ac.pack(anchor='w')
entry_Ac = tk.Entry(frame_controls)
entry_Ac.insert(0, str(params['Ac']))
entry_Ac.pack(fill='x')

lbl_noise = tk.Label(frame_controls, text='Ruido (std)')
lbl_noise.pack(anchor='w')
entry_noise = tk.Entry(frame_controls)
entry_noise.insert(0, str(params['noise']))
entry_noise.pack(fill='x')

lbl_att = tk.Label(frame_controls, text='Atenuación (factor)')
lbl_att.pack(anchor='w')
entry_att = tk.Entry(frame_controls)
entry_att.insert(0, str(params['attenuation']))
entry_att.pack(fill='x')

lbl_dist = tk.Label(frame_controls, text='Ganancia distorsión')
lbl_dist.pack(anchor='w')
entry_dist = tk.Entry(frame_controls)
entry_dist.insert(0, str(params['distortion_gain']))
entry_dist.pack(fill='x')

btn_update = tk.Button(frame_controls, text='Actualizar señal', command=actualizar_desde_entradas)
btn_update.pack(fill='x', pady=5)


def aplicar_ruido():
    # Añade ruido gaussiano con desviación estándar indicada
    nivel = float(params['noise'])
    senal = modulada + np.random.normal(0, nivel, len(modulada))
    plot_signals(senal, title_time='Señal con ruido', show_message=True)


def aplicar_atenuacion():
    # Multiplica la señal por un factor <1 para simular pérdida/atenuación
    factor = float(params['attenuation'])
    senal = factor * modulada
    plot_signals(senal, title_time='Señal atenuada', show_message=True)


def aplicar_distorsion():
    # Aplica una no-linealidad (tanh) con ganancia para simular distorsión
    g = float(params['distortion_gain'])
    senal = np.tanh(modulada * g)
    plot_signals(senal, title_time='Señal distorsionada', show_message=True)


def demodular_envolvente(use_affected=False):
    # Demodulación por envolvente; puede aplicar efectos antes de demodular
    senal = modulada.copy()
    if use_affected:
        if float(params['noise']) > 0:
            senal = senal + np.random.normal(0, float(params['noise']), len(senal))
        if float(params['attenuation']) != 1.0:
            senal = senal * float(params['attenuation'])
        if float(params['distortion_gain']) != 1.0:
            senal = np.tanh(senal * float(params['distortion_gain']))

    # Obtener señal analítica y su envolvente (módulo)
    ana = analytic_signal(senal)
    env = np.abs(ana)
    # Quitar DC y normalizar la envolvente para comparar visualmente con el mensaje
    env = env - np.mean(env)
    env = env / (np.max(np.abs(env)) + 1e-12) * np.max(np.abs(mensaje))

    plot_signals(senal, title_time='Señal y demodulada', show_message=True, demod=env)


# Menú superior (mantener opciones)
menu = Menu(ventana)
ventana.config(menu=menu)

archivo = Menu(menu, tearoff=0)
menu.add_cascade(label='Sistema', menu=archivo)
archivo.add_command(label='Salir', command=ventana.destroy)

graficas = Menu(menu, tearoff=0)
menu.add_cascade(label='Gráficas', menu=graficas)
graficas.add_command(label='Señal AM', command=lambda: plot_signals(modulada, title_time='Señal AM'))
graficas.add_command(label='Señal con Ruido', command=aplicar_ruido)
graficas.add_command(label='Señal Atenuada', command=aplicar_atenuacion)
graficas.add_command(label='Señal Distorsionada', command=aplicar_distorsion)
graficas.add_command(label='Demodular (envolvente)', command=lambda: demodular_envolvente(False))

analisis = Menu(menu, tearoff=0)
menu.add_cascade(label='Análisis', menu=analisis)
analisis.add_command(label='Actualizar y mostrar AM', command=actualizar_desde_entradas)
analisis.add_command(label='Demodular con efectos', command=lambda: demodular_envolvente(True))


# Título y ayuda
titulo = tk.Label(ventana, text='Georgeadis_Arias_ACT4-SyS', font=('Arial', 16, 'bold'))
titulo.place(x=10, y=10)

texto = tk.Label(ventana, text=('Seleccione parámetros y pulse "Actualizar señal".\n'
                                'Use el menú Gráficas/Análisis para aplicar efectos y demodular.'), justify='left')
texto.place(x=10, y=40)


# Inicializar señales y mostrar
generar_senales()
plot_signals(modulada, title_time='Señal AM')

ventana.mainloop()