# De las imágenes de reglas a un controlador en funcionamiento — Especificación de animación

## Objetivo

Mostrar cómo un conjunto verificado de lecturas ADC de potenciómetros atraviesa el controlador difuso de punto fijo del PIC de report12 y se convierte en órdenes de firmware, siguiendo el paso de reglas legibles a tablas C compiladas.

## Formato y duración

- HyperFrames, **1920 × 1080**, **30 fps**, **16:9**.
- Duración de imagen: **156,222 s × 30 fps = 4.686,66 fotogramas equivalentes**; la salida ocupa 4.687 fotogramas al redondear hacia arriba. Límite absoluto: **300 s / 5 min**. Se midieron las doce tomas del request actualizado y la imagen se ajustó a sus duraciones.
- Hay doce tomas de narración en español montadas desde `assets/voice/es-edited/`; la voz Kokoro `ef_dora` sigue provisional, pendiente de aprobación de naturalidad. Los WAV fuente en inglés y el set español anterior permanecen intactos. La escena final permanece en silencio.
- La música y los sonidos ligados a acciones son posibles, pero aún no hay una fuente musical seleccionada. Consultar `AUDIO_PLAN.md`; no sustituirla silenciosamente por audio generado o ajeno.

## Aspecto

- **Fondo:** tono neutro cálido y plano `#F2F3EF`; sin textura, grano, viñeta ni degradado.
- **Tinta principal:** `#182B33` para texto, reglas y contornos.
- **Acento de señal:** `#D9693C`, opacidad total solo en la lectura, regla activa o salida que se sigue. Rutas inactivas en `#8B999B`.
- **Identidad de curvas FIS:** usar sin cambios las gráficas suministradas al mostrar curvas reales. Todo redibujo explicativo debe corresponder a `system.fis` y no presentarse como captura.
- **Tipografía de títulos:** Inter 700, 72–96 px. **Texto general:** Inter 400, 34–42 px. **Etiquetas y valores técnicos:** JetBrains Mono 400/700, 30–36 px. El texto legible debe medir al menos 28 px a 1080p. Usar las fuentes locales de `assets/fonts/` con reglas explícitas `@font-face`.
- Mantener títulos y texto esencial dentro del 80 % de zona segura de título y los elementos visuales principales dentro del 90 % de zona segura de acción.
- Diagrama técnico plano: trazos oscuros nítidos y esquinas rectas; sin tarjetas, falsa interfaz de editor, vacío oscuro, brillos, partículas ni HUD decorativo.

## Elementos que deben entenderse sin explicación

- Los tres fragmentos auténticos suministrados de la tabla de reglas; conservar su contenido y proporción.
- La captura MATLAB/Simulink auténtica de 1920×1020 en `assets/screenshots/simulink-model.jpg`; preservar la interfaz y su proporción original.
- El modelo fuente correspondiente en `assets/models/report.slx`; su bloque Fuzzy Logic Controller referencia `report12/system.fis` respecto de la raíz del repositorio. La captura actualizada muestra `report12/system.fis` y `system.rules` en el panel de archivos. El límite UT del control deslizante es 18–30, mientras que el rango UT de la FIS es 16–30; mantener esta diferencia en las notas fuente.
- Tratamiento tipográfico de `system.rules`, `system.fis` y `fuzzytables.h` generado; son insertos diseñados, no capturas de aplicaciones inventadas.
- Explicación del generador: `generate_fis.py` valida las declaraciones/tabla, vincula cada conjunto de pertenencia nombrado con su forma existente en la plantilla, actualiza rangos/cantidades FIS y codifica la regla 41 con ID de pertenencia basados en 1. `generate_fuzzy_tables.py` valida directamente `system.fis` según los métodos/capacidades del evaluador C, escala datos de entrada por 100, normaliza coordenadas de curvas de salida respecto de sus rangos y emite arreglos C. Distinguir los ID de pertenencia desde 1 de la posición `fuzzy_rules[40]`, cuyo índice C comienza en 0.
- Un esquema integrado evaluador-PIC: cuatro potenciómetros con terminales exteriores **VDD/GND**, zigzags convencionales de resistencia y cursores conectados a `RA0/AN0`–`RA3/AN3`; bloque PIC genérico con `RB1/RB2` pasando por resistencias documentadas de 1 kΩ a controladores de motor `IRLZ44N` de lado bajo y diodos de rueda libre, `RB0` a un LED con resistencia limitadora y `RB3` como señal a un servomotor con fuente externa. Mostrar tierras comunes. Usar solo el vector de ejemplo comprobado.
- Apertura: mantener solo el título «De las imágenes de reglas a un controlador en funcionamiento» durante **1,1 s**; revelar el subtítulo «Reglas escaneadas → control con PIC» en 1,1 s. La primera captura fuente aparece durante el resto del primer clip de voz; consultar `index.html` para los límites actuales.
- Escena integrada de centroide/circuito: conservar el vector ADC/dominio/salidas trabajado sobre el circuito conectado correspondiente. Las ramas de salida distinguen las fuentes de motor, la limitación de corriente del LED y alimentación/señal/tierra del servomotor. No inventar número de chip, pinout del PIC, valor de resistencia LED ni medición de movimiento eléctrico.
- Escena final independiente de 5,1 s con conclusión en español, sin logotipo ni llamada a la acción; comienza en 147,248 s después de la escena del centroide.
- Esquema de entradas: cuatro potenciómetros separados entre líneas compartidas VDD/GND; cada cursor llega de RA0/AN0 a RA3/AN3. Representa solo el cableado de entrada, no una planta eléctrica simulada.
- Escena final dedicada: «Lee las reglas. Deja actuar al controlador», con LEER → INFERIR → ACTUAR; sin logotipo ni llamada a la acción.
- Las capturas fuente pasan directamente a la escena conceptual de OCR/archivo fuente, que comienza en 6,547 s y dura 5,291 s. Sus declaraciones y el ejemplo de la regla 41 corresponden a `system.rules`; la ilustración de extracción no se presenta como interfaz capturada ni como resultado intermedio literal de OCR. No insertar una tarjeta aparte con «48 reglas» después de la captura fuente.
- Cuatro cuentas ADC de 10 bits, valores correspondientes del dominio FIS, curvas de pertenencia, una regla activa y cuatro salidas devueltas.
- Pines de señal PIC, LED RB0, rutas de motor con MOSFET RB1/RB2, señal de servomotor RB3 y páginas de entrada/salida LCD. Nunca mostrar motores ni servomotor alimentados directamente desde E/S del PIC.

## Movimiento

- Cada animación es determinista al buscar y la impulsa un timeline GSAP pausado registrado en HyperFrames. Sin temporizadores, lecturas de red ni aleatoriedad no fijada.
- Los paneos de imágenes fuente usan movimientos contenedores `power2.inOut` de 0,4–0,7 s; las imágenes permanecen intactas y conservan su proporción original.
- El texto entra en 0,18–0,30 s con `power4.out` o una máscara/revelado directo. El texto ya colocado queda quieto; la salida usa un único movimiento `power3.in` de 0,18–0,28 s.
- Los datos pasan del origen al destino por una ruta visible; revelar una señal a la vez. Mantener quietos los elementos secundarios; evitar repetir el patrón de fundido/deslizamiento hacia arriba.
- Mantener el título inicial solo durante 1,1 s y después revelar el subtítulo. La escena integrada centroide/circuito dura 33,141 s: primero establece el vector verificado y después traza entradas y señales de actuador en un único esquema.
- El título es el único texto visible de 0 a 1,1 s. El subtítulo aparece en 1,1 s; la primera captura de la tabla comienza en 2,973218 s. Las tres capturas avanzan durante el resto del primer clip de voz y enlazan directamente con el diagrama OCR conceptual en 6,546667 s; no hay tarjeta de recuento. Los diagramas de generación muestran por separado reglas + plantilla FIS → `generate_fis.py` → `system.fis` actualizado, con un ejemplo de etiqueta a índice, y `system.fis` → `generate_fuzzy_tables.py` → arreglos de punto fijo; distinguen los ID de pertenencia de la posición del arreglo C.
- Los paneos de tablas y código solo resaltan/recortan el foco; nunca alteran valores fuente. Mantener visibles las conversiones del generador y marcarlas como codificaciones, no salidas del evaluador. Distinguir el recorrido de la cabecera generada, que termina en `FUZZY_RULE_COUNT 48u` y `fuzzy_rules`.
- El plano Simulink utiliza la captura suministrada sin alteraciones y un paneo de 0,5–0,8 s por las entradas Constant/Slider Gain, Mux, Fuzzy Logic Controller, Display y el estado de ejecución. No animar controles, cambiar cifras ni inventar etiquetas de conexión.
- La secuencia de hardware presenta primero cuentas ADC crudas, después valores de dominio, salidas del evaluador y, por último, órdenes GPIO/PWM/servo. No confundir voltaje, cuenta ADC, valor de dominio, porcentaje ni ángulo.

## Módulo de datos verificados

Usar un módulo de datos compartido para todas las etiquetas numéricas y diagramas:

```text
ADC:       AN0=585, AN1=512, AN2=887, AN3=819
Dominios:  UT=24.0, Tdiff=0.0, TD=18.0, EV=8.0
Salidas:   CS=50, Fs=80, Mo=16, Fn=84
Acciones:  M1=50% (10/20 pasos PWM), M2=80% (16/20 pasos),
           LED apagado (Mo < 50), servomotor 90° (Fn >= 50; pulso de 2 ms)
```

Este vector se compiló y evaluó contra `report12/fuzzy.c`. Es un ejemplo ilustrativo y verificado con el evaluador, no una captura de hardware. Los dominios FIS se escalan desde cuentas ADC de 10 bits sobre 0–1023. El firmware usa PWM de motor de 20 pasos a aproximadamente 1 kHz; el PWM del servomotor es de unos 50 Hz y asigna pulsos de 1–2 ms al rango 0–90°.

## Sonido

- La voz española activa consta de doce tomas del request actualizado. La síntesis Kokoro `ef_dora` a velocidad `0,95` es provisional: el usuario pidió una alternativa más natural. Las tomas fuente inglesas se conservan intactas y no están montadas; el cierre independiente permanece en silencio.
- Música prevista: pulso técnico instrumental y medido, elevación contenida en la salida verificada y cierre limpio. La pista, el tempo y la cuadrícula rítmica se definirán al seleccionar una fuente real; no adivinar el tempo.
- Usar tics escasos y suaves solo para la llegada visible de cuentas o valores y un único golpe grave en el resultado de regla/salida. Sin clics falsos, campanillas sintetizadas ni sonidos sin causa visible.
- El entorno no tiene una pista suministrada ni un motor local de música listo. Mantener la adquisición de música como tarea explícita y no como decisión silenciosa; consultar `AUDIO_PLAN.md`.

## Mapa de planos

- Consultar `index.html` y `VOICEOVER.md` para los límites actuales de escena/voz y las pausas de 80 ms. `STORYBOARD.md` refleja el corte vigente.

## Elementos prohibidos

- No fabricar interfaces/capturas, cronologías, afirmaciones de pruebas de hardware ni lecturas en vivo imaginarias.
- No reescribir la tabla fuente, presentar evidencia redibujada como original ni cambiar los valores de pertenencia/salida.
- No representar alimentación directa del PIC a motores/servomotor ni interpretaciones de salida sin respaldo.
- No usar degradados oscuros, brillos, partículas flotantes, tarjetas de vidrio, diseño de tres tarjetas, telemetría decorativa, rótulos de esquina ni HUD tecnológico genérico.
- Sin logotipo ni llamada promocional a la acción.

## Plan de capturas (inspección visual realizada)

- Los intervalos son fotogramas desde cero y semiabiertos a 30 fps. El corte español equivale a 4.686,66 fotogramas / 156,222 s; la salida se redondea a 4.687 fotogramas. Se deben revisar visualmente el timeline retimado y las transiciones de voz actualizadas.
- Generación **[775, 2.078)**: fuentes FIS/plantilla y conversión de la regla 41, tiempo local 0–17,1 s; captura Simulink original, 17,1–23,3933 s; conversión FIS-a-C, 23,3933–36,412 s; recorrido de la cabecera/inclusión, 36,412–43,4533 s.
- Curvas **[2.078, 2.298)**; C de punto fijo **[2.298, 2.702)**; vector de entrada **[2.702, 3.138)**; regla 41 **[3.138, 3.423)**.
- Circuito del centroide **[3.423, 4.418)**; cierre **[4.418, 4.571)**. Mantener separados los valores verificados y los de la captura Simulink.
- Antes de exportar, confirmar el ritmo en la vista previa y completar la comprobación de audio. Aún no se ha generado un video de entrega.