# Sistema de Modulación en Amplitud (AM)

Estudiante: Georgeadis Arias

Tutor: Ing. Luis Osvaldo Moreno Gaytán

Materia: Señales y Sistemas

---

Propósito del código
--------------------

Este proyecto implementa un sistema de modulación en amplitud (AM) con
interfaz gráfica. Permite generar una señal de mensaje senoidal, modularla
con una portadora, y estudiar su comportamiento bajo distintos efectos:

- Ruido aditivo (gaussiano)
- Atenuación (factor multiplicativo)
- Distorsión no lineal (tanh)

También incluye una demodulación por detección de envolvente (usando una
señal analítica aproximada vía FFT) para comparar la señal recibida con
la señal original.

La interfaz (Tkinter + matplotlib embebido) facilita ajustar parámetros
como frecuencia de muestreo, frecuencias y amplitudes, y visualizar en
tiempo/espectro los resultados.

Uso
---

1. Ejecutar el script:

```bash
python "Georgeadis_Arias_ACT4-SyS.py"
```

2. Ajustar parámetros en el panel izquierdo y pulsar `Actualizar señal`.
3. Usar el menú `Gráficas` o `Análisis` para aplicar efectos y demodular.

Requisitos
---------

- Python 3.8 o superior
- numpy
- matplotlib

Instalación de dependencias:

```bash
pip install numpy matplotlib
```

Archivo principal: `Georgeadis_Arias_ACT4-SyS.py`
