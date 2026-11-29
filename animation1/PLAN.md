# Animación 1 — Plan de producción

## Propósito

Crear un explicador animado del programa en `/home/marcos/Documents/projects/master/ia/report12`: un controlador difuso Mamdani basado en PIC, que lee cuatro potenciómetros y acciona dos salidas de motor, un LED, un servomotor y una pantalla LCD.

La película debe explicar **qué hace el programa** y **cómo se conectan sus partes**, sin afirmar conocer el orden cronológico real de programación. El historial Git disponible añade los informes en un solo commit; por ello, se seguirá el flujo lógico de la fuente, salvo que se aporte una historia de desarrollo más detallada.

## Público y mensaje central

- **Público:** personas con curiosidad técnica que quizá aún no conozcan la lógica difusa o el firmware embebido.
- **Idea central:** una tabla de reglas difusas legibles se traduce en un controlador de punto fijo que convierte lecturas de sensores en acciones concretas de hardware.
- **Pregunta guía:** ¿cómo se convierten cuatro controles analógicos en salidas coordinadas de un PIC?

## Duración y entrega

- Duración objetivo: **3–4 minutos**; el corte español retimado dura **2:36.222** (156,222 s) y se ajusta a las lecturas medidas; máximo: **5 minutos**.
- Formato de salida: **1920×1080, 30 fps** en HyperFrames.
- El request actualizado contiene doce tomas en español, sintetizadas provisionalmente con Kokoro `ef_dora` a 0,95×; las duraciones medidas retimaron la imagen a 156,222 s. El usuario pidió revisar una voz más natural. Los WAV fuente en inglés y el set español anterior permanecen intactos. La música y los efectos ligados a acciones siguen pendientes; ver `AUDIO_PLAN.md`.
- Usar diagramas originales para el algoritmo y el hardware. Para planos de flujos MATLAB/Octave y VS Code, utilizar únicamente capturas ya suministradas y referenciadas en el guion. No capturar, inventar ni redibujar las interfaces. Si falta una captura prevista, dejar ese plano pendiente o sustituirlo por un diagrama fiel o un fragmento de código fuente.

## Fuentes de referencia

Usar estos archivos como base factual de afirmaciones y elementos visuales:

- `/home/marcos/Documents/projects/master/ia/report12/README.md` — asignación de pines, notas de cableado, entradas/salidas y visión general del controlador.
- `/home/marcos/Documents/projects/master/ia/report12/system.rules` — cuatro variables de entrada, cuatro de salida, etiquetas de pertenencia, rangos y tabla de 48 reglas.
- `/home/marcos/Documents/projects/master/ia/report12/generate_fis.py` y `/home/marcos/Documents/projects/master/ia/report12/system.fis` — generación desde las reglas y la plantilla FIS existente; las gráficas de pertenencia originales están en `/home/marcos/Documents/projects/master/ia/animation1/assets/mfs/`.
- `/home/marcos/Documents/projects/master/ia/animation1/assets/screenshots/simulink-model.jpg` — captura MATLAB/Simulink suministrada por el usuario para el interludio de simulación; conservarla como imagen auténtica de la aplicación.
- `/home/marcos/Documents/projects/master/ia/animation1/assets/models/report.slx` — modelo Simulink preparado; su bloque de control referencia `report12/system.fis`. El límite inferior UT del control deslizante es 18; el rango UT de la FIS empieza en 16.
- `/home/marcos/Documents/projects/master/ia/report12/generate_fuzzy_tables.py`, `/home/marcos/Documents/projects/master/ia/report12/fuzzytables.h` y `/home/marcos/Documents/projects/master/ia/report12/fuzzystructs.h` — tablas privadas de punto fijo y sus tipos C, generados desde la FIS e incluidos por el evaluador al compilar el firmware.
- `/home/marcos/Documents/projects/master/ia/report12/fuzzy.c` y `/home/marcos/Documents/projects/master/ia/report12/fuzzy.h` — evaluación de pertenencia en punto fijo, activación de reglas, agregación, desfusificación por centroide y salidas cero si no se activa ninguna regla.
- `/home/marcos/Documents/projects/master/ia/report12/main.c`, `/home/marcos/Documents/projects/master/ia/report12/lcd.c` y `/home/marcos/Documents/projects/master/ia/report12/lcd.h` — muestreo y escalado ADC, temporizadores/PWM, salidas de servomotor/LED/motor y páginas LCD.
- `/home/marcos/Documents/projects/master/ia/report12/plot_membership_functions.m` — generación de gráficas a partir de la FIS.
- `/home/marcos/Documents/projects/master/ia/animation1/SPEC.md` y `/home/marcos/Documents/projects/master/ia/animation1/STORYBOARD.md` — especificación visual numérica y planificación de planos por fotogramas.
- `/home/marcos/Documents/projects/master/ia/animation1/AUDIO_PLAN.md` — estado de la música y tareas pendientes.

## Capturas suministradas y recursos preparados

- El usuario suministró una captura auténtica de MATLAB/Simulink en `/home/marcos/Documents/projects/master/ia/animation1/media/screenshot1.jpg`; la carpeta actualizada muestra `report12/report.slx`, `report12/system.fis` y `report12/system.rules`. La captura fuente está preparada como `assets/screenshots/simulink-model.jpg` para el interludio de simulación. No se suministraron capturas de VS Code ni Octave.
- Las capturas de aplicaciones son evidencia auténtica del flujo; no son requisito ni motivo para retrasar el resto de la historia.
- Si se quiere incluir una captura en el guion, indicar su ruta fuente exacta. Registrar qué aplicación o paso muestra, qué detalle debe observarse y el tiempo/tratamiento previsto (recorte, resaltado o acercamiento lento).
- No tomar capturas nuevas, buscar sustitutos ni inventar interfaces. Si no se ha suministrado la ruta de una captura, marcar el plano como `SCREENSHOT NEEDED` o utilizar gráficos/código derivados de la fuente.
- Durante la producción, preservar cada original y copiar la imagen suministrada en `/home/marcos/Documents/projects/master/ia/animation1/assets/screenshots/` con un nombre estable. Referenciar el recurso con una ruta relativa al proyecto en HyperFrames; no depender de rutas absolutas de la máquina al renderizar.
- Mantener fiel el contenido de las capturas. El recorte, encuadre y movimiento pueden guiar la atención, pero no alterar código ni resultados. No exponer credenciales ni datos personales; señalar cualquier detalle sensible para revisión en vez de modificarlo a escondidas.
- Las gráficas existentes en `/home/marcos/Documents/projects/master/ia/report12/mfs/` son recursos generados por el proyecto, no capturas de MATLAB/Octave ni VS Code. Sus copias idénticas byte a byte están preparadas en `/home/marcos/Documents/projects/master/ia/animation1/assets/mfs/`; usar esas rutas relativas y no describirlas como capturas de aplicaciones.

## Enfoque narrativo

Usar **un único ejemplo trabajado** como eje narrativo: un conjunto de lecturas claramente identificadas y verificadas en la fuente recorre el programa desde los potenciómetros, pasa por la inferencia difusa y llega a las salidas. Cada plano debe desarrollarse a partir del anterior, sin presentar todo el sistema como un diagrama estático.

Flujo lógico propuesto (solo como planificación; no es el guion de la película):

1. **Apertura — el problema de control:** mostrar cuatro mediciones cambiantes y plantear cómo decide un controlador qué hacer.
2. **Entradas — de lo físico a lo numérico:** identificar `UT`, `Tdiff`, `TD` y `EV`; mostrar cómo sus lecturas ADC se mapean a los rangos definidos por las reglas.
3. **Conjuntos difusos — los valores se vuelven grados:** introducir progresivamente las curvas de pertenencia originales y las etiquetas de la FIS.
4. **Diseño de reglas — decisiones legibles:** mostrar cómo el ejemplo activa reglas seleccionadas de la tabla de 48 filas; no mostrar toda la tabla a la vez.
5. **Simulación — inspección del modelo:** tras generar `system.fis`, mostrar la captura suministrada del modelo Simulink en ejecución como interludio auténtico. El `.slx` preparado referencia `report12/system.fis` respecto de la raíz del repositorio; una comprobación independiente en Octave confirma que los valores del control deslizante coinciden con Display. El panel de archivos de la captura aún muestra nombres `report.*`; no afirmar que sea la misma revisión guardada. Distinguir estos valores Simulink del vector C verificado posterior y anotar el rango del deslizador UT (18–30) frente al de la FIS (16–30).
6. **Generación — de la FIS a tablas C privadas:** tras Simulink, mostrar `system.fis` como entrada directa de `generate_fuzzy_tables.py` y la salida privada `fuzzytables.h`; mostrar cómo `fuzzy.c` la incluye y compila en el firmware, sin copiarla al PIC.
7. **Inferencia — combinar y resolver:** visualizar min/máx de Mamdani y la desfusificación por centroide según `fuzzy.c`; distinguir el diagrama conceptual de los valores de salida medidos.
8. **Firmware — del resultado a la acción:** seguir `fuzzy_evaluate` en el bucle del PIC hasta las velocidades de motor, el estado del LED y una de dos posiciones del servomotor; mostrar el LCD alternando páginas de entrada y salida.
9. **Resultado — seguir un ciclo de datos completo:** animar las tensiones de cursor de los potenciómetros por AN0–AN3, cuentas ADC, valores escalados al dominio FIS, `fuzzy_evaluate` y órdenes devueltas para motores/LED/servomotor. Si el tiempo lo permite, mostrar el PWM real de motor RB1/RB2, la lógica del LED RB0, el pulso de servomotor RB3 y terminar con las páginas de entrada/salida del LCD. Cerrar con la idea de que las reglas legibles se han convertido en control integrado.

## Reglas de precisión

- Todo ejemplo numérico y salida mostrado debe poder reproducirse desde el código fuente. Verificar cada vector de entrada con el evaluador antes de guionarlo como ejemplo factual.
- Separar los hechos del proyecto de las ilustraciones creativas. Rotular explícitamente los rangos ilustrativos, el hardware simulado y las visualizaciones simplificadas.
- Describir las cuatro entradas de potenciómetro y las salidas `CS`, `Fs`, `Mo` y `Fn` tal como están documentadas. Según el README, `CS` y `Fs` controlan la velocidad del motor, `Mo` controla el LED y `Fn` selecciona la posición del servomotor.
- Explicar que los valores ADC se escalan linealmente a los rangos FIS configurados y que la inferencia utiliza aritmética de punto fijo y desfusificación por centroide.
- Si no se activa ninguna regla, el evaluador devuelve salidas cero; no insinuar recuperación de errores ni propiedades de seguridad física más allá de lo documentado.
- No afirmar rendimiento de control medido, calidad de respuesta, pruebas de hardware ni cronología de desarrollo sin evidencia.
- Mantener concisos y fieles al README los detalles de seguridad eléctrica; nunca mostrar pines PIC alimentando directamente motores o servomotor.

## Preparación de la animación

- El guion español y el corte localizado están en `/home/marcos/Documents/projects/master/ia/animation1/SCRIPT.md`; la implementación está en `index.html` y `compositions/01-source.html` a `11-close.html`.
- La dirección artística numérica y los rangos de fotogramas están en `/home/marcos/Documents/projects/master/ia/animation1/SPEC.md` y `/home/marcos/Documents/projects/master/ia/animation1/STORYBOARD.md`.
- La explicación de los generadores sigue los scripts fuente: `generate_fis.py` analiza las declaraciones y la tabla rotulada, conserva las formas de pertenencia coincidentes de la plantilla FIS y emite reglas FIS indexadas; `generate_fuzzy_tables.py` valida el subconjunto FIS admitido y emite tablas C escaladas y normalizadas. Los ID de pertenencia empiezan en 1; la regla 41 ocupa la posición C `fuzzy_rules[40]`, cuyo índice comienza en 0.
- Las capturas y gráficas originales están preparadas en rutas relativas de `assets/`. Las capturas permanecen idénticas byte a byte; la tabla solo se encuadra mediante CSS.
- El timeline raíz contiene diez composiciones a 1920×1080, 30 fps y 156,222 s (2:36.222). Las doce tomas del request actualizado tienen duraciones medidas en `voiceover-assets.json`; la guía se reconstruye mediante `scripts/assemble_voiceover_guide.py`. El manifiesto inglés se conserva en `voiceover-assets.en-original.json`; los WAV originales ingleses y el set español anterior permanecen intactos. La escena final sigue en silencio.
- El vector verificado se distingue de los valores de la captura Simulink. La regla 41 se muestra en un recorte de la fuente original con una explicación aparte, fiel a la fuente.
- La escena integrada centroide/PIC utiliza el vector ADC verificado `{585,512,887,819}` y devuelve `{CS=50,Fs=80,Mo=16,Fn=84}`. Los potenciómetros P1–P4 reproducen el aspecto del recurso `media/Potentiometer_symbol.svg` mediante un zigzag a tamaño final, vástago oscuro y cursor abierto (sin transformaciones de escala); la punta queda 16 unidades SVG a la izquierda del centro del cursor y el vástago se inclina hasta alcanzarla. Solo las señales analógicas se animan en naranja sobre conductores oscuros. Sus terminales exteriores se conectan a buses VDD y GND separados. RB1/RB2 pasan por resistencias serie de 1 kΩ a las compuertas de la geometría MOSFET exacta de `media/Mosfet_n-ch_circuit.svg2.svg`; las superposiciones naranjas de RB0/RB3 siguen los cables reubicados del LED y servomotor. El estilo `.pot-resistor` compartido conserva correctas las resistencias de compuerta y LED. La línea de motor +5V tiene un montante vertical adyacente pero aislado junto a VDD del PIC; los pines del PIC no alimentan las cargas de motor. La última comprobación está en `.hyperframes/artifacts/checks/777ce477-6006-49d3-b4f7-043bf61454b3.json`; `REVIEW.md` registra capturas y resultados.
- La música sigue pendiente y no hay catálogo autenticado ni motor MusicGen local listo. Consultar `AUDIO_PLAN.md`. No inventar un archivo musical ni insinuar que la vista previa contiene música.
- Próximo paso: revisar en la vista previa HyperFrames `http://127.0.0.1:3002/#project/animation1` el nuevo guion, la pronunciación provisional `ef_dora` y el ritmo retimado; aprobar la voz o habilitar una alternativa española y decidir la banda sonora antes de las comprobaciones de audio y el render de entrega.