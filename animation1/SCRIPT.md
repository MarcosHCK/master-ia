# Animación 1 — Guion

**Título de trabajo:** De las imágenes de reglas a un controlador en funcionamiento
**Formato:** Guion de explicador animado; no es código de animación
**Duración actual:** 2:36.222 (156,222 s; por debajo del máximo de cinco minutos)
**Imagen:** 1920×1080, 30 fps, 16:9
**Voz:** Doce tomas en español, guion actualizado en `voiceover-request.json` y síntesis provisional con Kokoro `ef_dora` a velocidad `0.95`. Los WAV originales en inglés y los anteriores WAV españoles se conservan. El usuario pidió evaluar una voz española más natural; Kokoro solo ofrece `ef_dora` en español y HeyGen requiere inicio de sesión. La música sigue pendiente.
**Eje narrativo:** Las tres capturas originales se convierten en `system.rules` y `system.fis`; un modelo Simulink enlazado sirve como interludio de simulación, y después la FIS se transforma en tablas privadas de punto fijo compiladas en el firmware. Un vector de entrada verificado recorre el evaluador hasta las salidas del PIC.

## Reglas de producción del guion

- La apertura muestra solo el título «De las imágenes de reglas a un controlador en funcionamiento» durante 1,1 s. El subtítulo «Reglas escaneadas → control con PIC» aparece en 1,1 s; las tres capturas siguen durante el resto de la primera narración. Mantenerlas intactas y con su relación de aspecto original.
- El paso de OCR se basa en lo indicado por el usuario: las tres imágenes se entregaron a un chat LLM para extraer el texto y organizarlo en `report12/system.rules`. No hay captura de ese chat. Mostrar el proceso como diagrama conceptual basado en la fuente, no como interfaz reconstruida. Mantener nombres y rangos reales; identificar la regla 41 como fila representativa. No sugerir que los pasos o la composición ilustrados son una captura literal del OCR.
- Se suministró una captura auténtica de MATLAB/Simulink en `assets/screenshots/simulink-model.jpg`; usar la imagen original, conservar su contenido y relación de aspecto y no redibujar la interfaz. No se suministraron otras capturas de VS Code o MATLAB/Octave. Las demás vistas de archivo son composiciones tipográficas basadas en la fuente, no supuestas capturas de aplicaciones.
- Todo fragmento de código decorativo se copia literalmente del archivo citado. Los gráficos pueden explicar el código, pero no deben parecer capturas auténticas de interfaces.
- El ejemplo trabajado se etiqueta como **ilustrativo / verificado con el evaluador**, no como captura de hardware. Las entradas y salidas se comprobaron compilando `report12/fuzzy.c` con un arnés de prueba externo; no se modificó el código fuente del proyecto.
- La secuencia sigue la lógica del flujo fuente; no afirma ser el orden cronológico de desarrollo del autor.

## Guion

### 1. INTRODUCCIÓN + LAS FUENTES — TRES IMÁGENES DE REGLAS
**00:00–00:08.829333**

**IMAGEN / ACCIÓN**
Abrir con **«De las imágenes de reglas a un controlador en funcionamiento»** durante exactamente 1,1 s; no mostrar la tabla ni otro texto durante esa pausa. En 1,1 s, revelar **«Reglas escaneadas → control con PIC»**. Al avanzar la narración, recorrer las tres tablas fuente originales: `rules1.png` → `rules2.png` → `rules3.png`. Mostrar cada imagen con claridad y un leve movimiento de encuadre. Fundir la última imagen y su rótulo en español antes del corte a la escena de OCR/archivo fuente. No añadir una tarjeta final solo con el recuento ni alterar la tabla.

**TEXTO EN PANTALLA**
**00:00–00:01.1 — Solo «De las imágenes de reglas a un controlador en funcionamiento».**
**Desde 00:01.1 — Título + «Reglas escaneadas → control con PIC» hasta la transición a las capturas.**
**«CAPTURA ORIGINAL · 01»** → **«CAPTURA ORIGINAL · 02»** → **«CAPTURA ORIGINAL · 03»**; la última imagen desaparece antes de la escena OCR/archivo fuente.

**SONIDO**
Comienza una base musical curiosa y medida. Tres acentos discretos para la llegada de las imágenes; sin clics de ratón falsos.

**FUENTES DE IMAGEN**
- `/home/marcos/Documents/projects/master/ia/animation1/media/rules1.png` — encabezado y regla 1.
- `/home/marcos/Documents/projects/master/ia/animation1/media/rules2.png` — reglas 2–24 e inicio de la regla 25.
- `/home/marcos/Documents/projects/master/ia/animation1/media/rules3.png` — desde la regla 25 hasta la 48.

### 2. EL OCR SE CONVIERTE EN UN ARCHIVO FUENTE
**00:08.829333–00:14.2**

**IMAGEN / ACCIÓN**
Mostrar las tres imágenes fuente intactas como entradas de un diagrama claramente rotulado **OCR CONCEPTUAL · EJEMPLO BASADO EN LAS FUENTES**. La indicación «LEER → EXTRAER» conduce a declaraciones representativas de `system.rules`: `UT [16, 30]` con `bajo / óptimo / alto`, `Tdiff [-5, 5]` con `negativo / cero / positivo / grande`, `TD [5, 20]` y `EV [0, 10]`. Destacar brevemente la regla 41 real (`óptimo · cero · húmedo · alto` → `medio · rápido · de · hacia`) como ejemplo de una fila original; después, reunir las declaraciones y filas numeradas en el nombre de archivo fuente `system.rules`. Aclarar que la extracción mostrada es conceptual; preservar todos los píxeles y no presentar pasos intermedios inventados como resultado literal de OCR, interfaz o conversación.

**TEXTO EN PANTALLA**
Tres capturas originales → **OCR CONCEPTUAL** → declaraciones basadas en la fuente + ejemplo de regla 41 → **`system.rules`** (4 entradas · 4 salidas · 48 reglas numeradas)

**SONIDO**
Un sonido suave acompaña la composición del texto; el pulso musical enlaza directamente con el siguiente paso.

### 3. DAR VOCABULARIO A LAS REGLAS
**00:14.2–00:25.629333**

**IMAGEN / ACCIÓN**
A partir de las declaraciones reales al inicio de `system.rules`, traer cuatro nombres de entrada desde la izquierda y cuatro nombres de salida desde la derecha. Mantener una disposición relacional, no una fila de tarjetas. Presentar las etiquetas de pertenencia y el rango de cada variable al nombrarla; no mostrar la tabla completa de 48 filas.

**TEXTO EN PANTALLA**
Entradas: `UT` · `Tdiff` · `TD` · `EV`
Salidas: `CS` · `Fs` · `Mo` · `Fn`
Los rangos aparecen con sus etiquetas: `UT [16, 30]`, `Tdiff [-5, 5]`, `TD [5, 20]`, `EV [0, 10]`.

**SONIDO**
Cuatro tics bajos y diferenciados para las entradas; cuatro respuestas para las salidas. Sin campanillas sintetizadas.

### 4. DE LA TABLA DE REGLAS A LA FIS
**00:25.629333–01:08.466667**

**IMAGEN / ACCIÓN**
Mostrar las dos rutas de generación con entradas y salidas diferenciadas; no sugerir que Simulink produce la cabecera C:

1. **00:25.629333–00:41.069333 (15.44 s):** Separar visualmente los aportes. `system.rules` contiene nombres, rangos, etiquetas y 48 reglas; la plantilla `system.fis` aporta ajustes y formas de pertenencia. El nodo conceptual `generate_fis.py` analiza y valida las declaraciones y la tabla, vincula las etiquetas con la plantilla, actualiza rangos y cantidades y convierte las etiquetas de las filas en índices FIS. Ejemplo: `óptimo · cero · húmedo · alto → medio · rápido · de · hacia` pasa a `2 2 2 2, 2 3 1 2 (1) : 1`. Los ID de pertenencia en este registro empiezan en 1. El generador conserva el tipo y los parámetros de las curvas coincidentes; no deduce sus formas a partir de las reglas. La plantilla y la salida usan la misma ruta `system.fis`. Los ejemplos de formas son marcas explicativas basadas en la plantilla, no capturas de pantalla.
2. **00:41.069333–00:47.741333 (6.672 s):** Insertar la captura suministrada `assets/screenshots/simulink-model.jpg` como evidencia genuina de MATLAB/Simulink y conservar su relación de aspecto 1920×1020. La carpeta actual muestra `report12/report.slx`, `report12/system.fis` y `report12/system.rules`. Recorrer sus cuatro entradas Constant/Slider Gain, el Mux y Fuzzy Logic Controller hasta Display. El `.slx` enlaza la FIS visible. Los valores `{19.2719, 0.11521, 12.2581, 8.3871}` se evaluaron en Octave y producen `{26.0980, 80, 0.8344, 0.8344}`, coincidentes con Display redondeado. Identificarlos como valores de la simulación de Simulink, distintos del vector del evaluador C. El límite inferior UT del control deslizante es 18; el dominio UT de la FIS empieza en 16. Es una simulación del modelo de control difuso, no del circuito o la planta eléctrica.
3. **00:47.741333–01:00.962667 (13.221333 s):** Mostrar la ruta independiente `system.fis` → `generate_fuzzy_tables.py` → `fuzzytables.h`; Simulink no es una entrada. Resumir el contrato FIS admitido: Mamdani, métodos min/máx/centroide configurados, funciones triangulares/trapezoidales, reglas AND de peso unitario, cuatro entradas/salidas y capacidades acotadas. Mostrar conversiones verificadas: UT `[16,30]` → `input_min=1600`, `input_span=1400`; trapecio UT bajo `[15,16,21,24]` → `[1500,1600,2100,2400]`; Fn hacia `[0.5,1,1.5]` normalizado en Fn `[0,1]` → triángulo `{50,100,150,150}`. La regla 41 mantiene ID de pertenencia desde 1 `{2,2,2,2} → {2,3,1,2}` en la posición C desde cero `fuzzy_rules[40]`. Son codificaciones de tablas, no salidas del evaluador; la evaluación ocurre en `fuzzy.c`.
4. **01:00.962667–01:08.466667 (7.504 s):** Dar tiempo para leer la cabecera generada: `input_min[]`, `input_span[]`, `input_mfs[][]`, `output_mfs[][]`, `FUZZY_RULE_COUNT 48u` y `fuzzy_rules[48]`. Mostrar cómo `fuzzy.c` la incluye y terminar en la compilación del firmware. La cabecera se compila; no se copia ni se carga por separado al microcontrolador.

**TEXTO EN PANTALLA**
**«system.rules + plantilla FIS existente → `generate_fis.py` → system.fis actualizado»**
**«Etiquetas de regla 41 → ID de pertenencia FIS (desde 1): `2 2 2 2, 2 3 1 2`»**
**«Simulación independiente del modelo de control en Simulink»**
**«`system.fis` → `generate_fuzzy_tables.py` → `fuzzytables.h`»**
**«Rangos y funciones de entrada × 100 · curvas de salida normalizadas a sus rangos»**
**«Regla 41 → `fuzzy_rules[40]` · posición C desde 0; ID de pertenencia desde 1»**
**«`fuzzy.c` incluye las tablas generadas → compilación del firmware»**

**RECORRIDOS RÁPIDOS / DETALLES LEGIBLES**
1. `report12/system.rules`: mostrar las declaraciones y el encabezado alineado de la tabla; después, recorrer brevemente las filas numeradas.
2. `report12/system.fis`: mostrar `[System]`, `Type='mamdani'`, `NumInputs=4`, `NumOutputs=4`, `NumRules=48` y `DefuzzMethod='centroid'`; recorrer las secciones de entradas/salidas y terminar en `[Rules]`.
3. Usar una fila fuente coincidente de la regla 41 y su línea FIS indexada exacta. Los ID de pertenencia permanecen basados en 1 en la regla FIS y el registro C; solo la posición del arreglo C es desde 0, así que la regla 41 ocupa `fuzzy_rules[40]`.
4. `assets/screenshots/simulink-model.jpg`: captura genuina de MATLAB/Simulink. Enfocar las cuatro entradas, Mux, Fuzzy Logic Controller, estado de ejecución, Display y carpeta `report12`. El `.slx` preparado referencia `report12/system.fis`; no redibujar la interfaz. Los valores de Display pertenecen al ejemplo Simulink y no al vector C posterior.
5. `report12/fuzzytables.h`: mostrar valores emitidos de escalado, salidas normalizadas y el registro indexado de la regla 41. Un triángulo se almacena con cuatro coordenadas (`a,b,c,d`), donde `d=c`; una curva de salida puede superar 100 si su rango FIS lo requiere. Después, recorrer las macros, arreglos y tabla de reglas. Las vistas de archivo que no son capturas usan tipografía derivada de la fuente, no simulan capturas de VS Code. Mantener legibles los detalles a 1080p.

**SONIDO**
Un ritmo mecánico contenido se suma a la música a medida que avanzan las etapas. Mantener brevemente la captura original de Simulink, sin sonidos de interfaz inventados; tics suaves y diferenciados marcan las etapas FIS y cabecera C. Un golpe grave y discreto marca la incorporación de las tablas al firmware.

**FUENTE / PRECISIÓN**
`generate_fis.py` usa por defecto `system.rules` en `--rules`, la plantilla `system.fis` en `--template` y la misma ruta para `--output`. Analiza las declaraciones y localiza las columnas de entrada/salida mediante el encabezado de tabla; comprueba rangos, etiquetas únicas y válidas y numeración consecutiva; compara etiquetas MF sin distinguir mayúsculas; conserva el tipo y parámetros de cada curva coincidente; actualiza rangos y cantidades y reescribe las reglas con ID de pertenencia basados en 1. La regla 41 corresponde a los antecedentes `{2,2,2,2}` y consecuentes `{2,3,1,2}`. No diseña funciones de pertenencia.

`generate_fuzzy_tables.py` lee directamente esa FIS. Admite solo el sistema y métodos Mamdani configurados, MF `trimf`/`trapmf`, reglas AND de peso unitario, exactamente cuatro entradas/salidas, hasta 255 reglas, hasta cuatro MF de entrada y tres de salida, coordenadas finitas y valores dentro de los campos con signo de 16 bits. Los rangos de entrada y coordenadas MF se multiplican por 100 y se redondean al entero más cercano con empate hacia arriba. Las coordenadas de salida se normalizan según el rango propio de cada salida a una escala nominal de 0–100 (por eso, coordenadas fuera del rango pueden codificarse por debajo de 0 o por encima de 100); se redondean y almacenan en la misma estructura C de cuatro coordenadas. En triángulos, `d=c`; por tanto, Fn `[0,1]` con `toward` `[0.5,1,1.5]` se convierte en `{50,100,150,150}`. Los ID de pertenencia FIS siguen basados en 1; la regla 41 ocupa la posición C `fuzzy_rules[40]`. `fuzzy.c` incluye la cabecera generada y evalúa sus tablas; la cabecera se compila en el firmware, no se carga por separado.

La carpeta actual de MATLAB visible en la captura enumera `report12/report.slx`, `report12/system.fis` y `report12/system.rules`. El bloque controlador del `.slx` preparado referencia `report12/system.fis`; Simulink es una simulación independiente, no una entrada para la generación de tablas. Los valores de los controles Slider Gain `{19.2719, 0.11521, 12.2581, 8.3871}` se evaluaron con la FIS actual en Octave y producen `{26.0980, 80, 0.8344, 0.8344}`, coincidentes con los valores redondeados de Display `{26.1, 80, 0.8344, 0.8344}`. Mantenerlos separados del vector C posterior. El límite inferior UT del control deslizante es 18, mientras que el rango UT de la FIS es `[16,30]`; conservar esa diferencia.

### 5. VER LAS CURVAS DE PERTENENCIA
**01:08.467–01:15.928**

**IMAGEN / ACCIÓN**
Usar las gráficas originales generadas para report12. Comenzar con `assets/mfs/UT.png` y pasar después a `assets/mfs/Tdiff.png`. Recorrer las curvas y rótulos existentes sin redibujarlos con otro resultado. Un pequeño rótulo de fuente identifica `plot_membership_functions.m` como generador.

**TEXTO EN PANTALLA**
**«Un valor puede pertenecer a un conjunto en distintos grados»**
**«La forma de la curva proviene de la FIS»**

**SONIDO**
La música se abre ligeramente; un sonido suave de trazo acompaña cada curva.

### 6. PORTAR LA LÓGICA A C DE PUNTO FIJO
**01:15.928–01:31.730**

**IMAGEN / ACCIÓN**
Pasar de una curva de pertenencia original a un fragmento literal de `fuzzy.c`. Mostrar la escala entera de pertenencia y los parámetros de punto fijo, y después el bucle de reglas. Animar una pertenencia limitando la fuerza de la regla y combinar los consecuentes activos con agregación por máximo. Mostrar solo las líneas de fuente y el diagrama necesarios para explicarlo.

**TEXTO EN PANTALLA**
**«Pertenencia sin coma flotante»**
**«Entradas y curvas usan escala de punto fijo»**
**«Fuerza de regla: mínimo de las pertenencias de entrada»**
**«Los consecuentes se combinan por máximo»**

**FUENTE / PRECISIÓN**
`fuzzy.c` escala los grados de pertenencia a `0–1000`; hay 48 reglas. Representar las operaciones mínimo/máximo tal como las implementa el código.

### 7. ENTRA UN VECTOR DE ENTRADA
**01:31.731–01:47.619**

**IMAGEN / ACCIÓN**
Introducir un vector ADC ilustrativo de 10 bits con rótulo. Recorrer el mapeo lineal de entrada del evaluador; cada valor convertido aterriza en su gráfica de pertenencia correspondiente. Aclarar que son valores de demostración seleccionados, no lecturas en vivo de hardware conectado.

**TEXTO EN PANTALLA**
**«Entrada ADC ilustrativa · verificada con el evaluador»**
`UT 585 → 24`  ·  `Tdiff 512 → 0`
`TD 887 → 18`  ·  `EV 819 → 8`

**SONIDO**
Cuatro tics suaves al aparecer los valores convertidos. El ritmo hace una pausa cuando los cuatro están colocados.

### 8. SE ACTIVA LA REGLA 41
**01:47.619–01:58.813**

**IMAGEN / ACCIÓN**
Volver a `assets/screenshots/rules3.png`. Ampliar la fila 41 real sin redibujarla ni alterarla. Vincular con esa fila las etiquetas del ejemplo trabajado. Después, transformar los cuatro antecedentes en cuatro consecuentes, conservando la grafía y las mayúsculas de la tabla original en la evidencia.

**TEXTO EN PANTALLA**
**«Regla 41»**
`óptimo · cero · húmedo · alto`
se convierte en
`medio · rápido · de · hacia`

**SONIDO**
Un golpe grave y suave al encuadrar la fila real; un tic breve y diferenciado para cada consecuente.

**FUENTE / PRECISIÓN**
En este vector seleccionado, los valores de entrada coinciden con los picos o mesetas de `optimal`, `zero`, `humid` y `high`, por lo que corresponde la regla 41. La fila procede de `/home/marcos/Documents/projects/master/ia/report12/system.rules` y de la captura suministrada `assets/screenshots/rules3.png`.

### 9. SALIDAS DEL CENTROIDE → CIRCUITO PIC
**01:58.899–02:31.122**

**IMAGEN / ACCIÓN**
Unificar el resultado del evaluador y el hardware PIC en una escena esquemática continua. Mantener el vector ADC verificado y las cuatro salidas en una franja legible sobre el circuito para que cada número se relacione con su ruta física. Mostrar cuatro símbolos estándar de potenciómetro/resistencia entre líneas compartidas `VDD` y `GND`; cada cursor entra a una entrada analógica genérica del PIC, `RA0/AN0` a `RA3/AN3`. `RB1` y `RB2` pasan por resistencias de puerta independientes de 1 kΩ hacia dos interruptores MOSFET `IRLZ44N` de lado bajo; cada motor tipo 130 tiene su propia rama de alimentación y diodo de rueda libre. `RB0` llega a LED1 mediante una resistencia limitadora; en este vector el LED está apagado. `RB3` solo proporciona la señal de control del servomotor; S1 tiene alimentación separada. Unir a tierra común la tierra del PIC, los retornos de ambos motores, la de los potenciómetros y la alimentación del servomotor. Revelar los cuatro cursores en orden y después trazar las cuatro señales de salida hasta sus cargas. No inventar el pinout del PIC ni insinuar que un pin de salida alimenta directamente un actuador.

**TEXTO EN PANTALLA**
`AN0 585 → UT 24.0` · `AN1 512 → Tdiff 0.0` · `AN2 887 → TD 18.0` · `AN3 819 → EV 8.0`
`CS 50 → M1 50% (10/20 pasos PWM)` · `Fs 80 → M2 80% (16/20 pasos)`
`Mo 16 < 50 → LED apagado` · `Fn 84 ≥ 50 → servomotor 90° (pulso de 2 ms)`
`RB1 / RB2 → 1 kΩ → puertas IRLZ44N` · `RB0 → resistencia limitadora → LED1` · `RB3 → señal del servomotor`
`PIC · potenciómetros · alimentación de motores · alimentación del servomotor → tierra común`

**SONIDO**
Tics sutiles siguen las cuatro señales de entrada y las cuatro de salida; sin arcos eléctricos falsos, clics de interfaz ni alertas celebratorias.

**FUENTE / PRECISIÓN**
El vector verificado por el evaluador `{585, 512, 887, 819}` se transforma en dominios `{UT=24.0, Tdiff=0.0, TD=18.0, EV=8.0}` y devuelve `{CS=50, Fs=80, Mo=16, Fn=84}`. `report12/README.md` documenta la correspondencia potenciómetro-AN, el LED `RB0` con limitación de corriente, el PWM de motor `RB1/RB2`, la señal del servomotor `RB3`, interruptores IRLZ44N de lado bajo, resistencias de puerta de 1 kΩ, diodos de rueda libre, fuentes separadas y tierra común. El firmware C enciende el LED con `Mo >= 50` y ordena 90° con `Fn >= 50`; por tanto, este vector deja el LED apagado y ordena un pulso de 2 ms / 90°. Es un resultado ilustrativo del evaluador, no una medición de movimiento físico. No se especifican ni inventan el pinout exacto del PIC ni el valor de la resistencia del LED.

## Entrega de recursos y capturas

Las tres capturas de la tabla suministradas por el usuario aparecen tras el título y también sirven como evidencia de la fila 41. La captura Simulink se utiliza en la escena 4. Preservar los originales en `/home/marcos/Documents/projects/master/ia/animation1/assets/screenshots/`:

| Uso en el guion | Ruta de la fuente | Notas |
| --- | --- | --- |
| Primera captura tras el título | `assets/screenshots/rules1.png` | Copia preparada idéntica byte a byte; comienza en 2.973218 s, tras el título y la narración inicial. |
| Reglas 2–24 e inicio de la fila 25 | `assets/screenshots/rules2.png` | Copia preparada idéntica byte a byte; mantener legible el texto de la tabla. |
| Regla 25 hasta la regla 48 | `assets/screenshots/rules3.png` | Copia preparada idéntica byte a byte; volver a usar para mostrar la fila 41. |
| Modelo de control Simulink | `assets/screenshots/simulink-model.jpg` | Captura original de 1920×1020; preservar la interfaz y sus rótulos. |
| Modelo fuente de Simulink | `/home/marcos/Documents/projects/master/ia/animation1/assets/models/report.slx` | Copia preparada idéntica byte a byte de `report12/report.slx`; su bloque Fuzzy Logic Controller referencia `report12/system.fis`. |

Las copias fuente están preparadas en `assets/screenshots/rules1.png`, `assets/screenshots/rules2.png`, `assets/screenshots/rules3.png` y `assets/screenshots/simulink-model.jpg`; los originales permanecen en `media/`. Las gráficas originales están en `assets/mfs/`. La captura de Simulink es la única interfaz de MATLAB/Simulink suministrada. No hay capturas de chat LLM, VS Code ni Octave; no inventar esas interfaces.

## Fuentes y notas de verificación (no aparecen en pantalla)

- Tabla de reglas y declaraciones: `/home/marcos/Documents/projects/master/ia/report12/system.rules`.
- Paso de OCR a archivo fuente: indicado por el usuario; las tres imágenes están en las rutas anteriores. La numeración visible y el archivo fuente abarcan las reglas 1–48.
- Generación de la FIS: `/home/marcos/Documents/projects/master/ia/report12/generate_fis.py`; FIS de plantilla/salida: `/home/marcos/Documents/projects/master/ia/report12/system.fis`.
- Generación de tablas C: `/home/marcos/Documents/projects/master/ia/report12/generate_fuzzy_tables.py` lee `system.fis` y emite la cabecera privada `/home/marcos/Documents/projects/master/ia/report12/fuzzytables.h`; `fuzzy.c` la incluye y la compilación C incorpora las tablas al firmware. La cabecera se genera y se ignora en el control de versiones; no se carga por separado al microcontrolador.
- Generador de gráficas de pertenencia y gráficas originales: `/home/marcos/Documents/projects/master/ia/report12/plot_membership_functions.m` y `/home/marcos/Documents/projects/master/ia/report12/mfs/`; las copias del proyecto están en `assets/mfs/`.
- Evaluador de punto fijo: `/home/marcos/Documents/projects/master/ia/report12/fuzzy.c` y `/home/marcos/Documents/projects/master/ia/report12/fuzzy.h`.
- Bucle del PIC, periféricos y LCD: `/home/marcos/Documents/projects/master/ia/report12/main.c`, `/home/marcos/Documents/projects/master/ia/report12/lcd.c`, `/home/marcos/Documents/projects/master/ia/report12/lcd.h` y `/home/marcos/Documents/projects/master/ia/report12/README.md`.
- El vector de prueba se compiló y ejecutó contra el `fuzzy.c` actual: ADC `{585, 512, 887, 819}` se transforma en `{UT=24.0, Tdiff=0.0, TD=18.0, EV=8.0}` y devuelve `{CS=50, Fs=80, Mo=16, Fn=84}`. El arnés de prueba fue temporal y no forma parte del proyecto.
- El guion está implementado en `/home/marcos/Documents/projects/master/ia/animation1/index.html` y `compositions/01-source.html` a `11-close.html`. Las capturas originales de reglas y Simulink permanecen intactas en `assets/screenshots/`. El corte español actualizado dura 156,222 s (2:36.222), dentro del máximo de cinco minutos; las doce tomas nuevas y la guía se generaron. La voz aún es provisional y necesita revisión de naturalidad. No se ha generado el render de entrega; la música sigue pendiente según `AUDIO_PLAN.md`.
