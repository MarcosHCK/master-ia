# Voz en off — De las imágenes de reglas a un controlador en funcionamiento

**Estado:** El guion español actualizado está en `voiceover-request.json` y contiene 12 lecturas. Se sintetizó una versión de prueba con Kokoro `ef_dora` a 0,95×; sus WAV están en `assets/voice/es-edited/` y sus duraciones medidas en `voiceover-assets.json`. El audio fuente inglés permanece intacto en `assets/voice/`.

**Voz:** Kokoro ofrece solo una voz nativa española instalada aquí, `ef_dora`. Como el usuario considera poco natural su sonido, esta síntesis es provisional hasta revisar el preview o probar una voz alternativa. En este entorno las voces alternativas en español requieren HeyGen y no hay sesión iniciada.

**Duración de imagen:** 2:36.222 (156,222 s). Se reajustaron las ventanas para las tomas nuevas; el cierre independiente sigue durando 5,1 s y permanece sin narración.

**Mezcla:** Catorce tomas antiguas fueron sustituidas por las doce lecturas del request. Las nuevas tomas se alinean consecutivamente con 80 ms de pausa, empezando en 00:00.600. La guía `renders/voiceover-timing-preview.wav` reproduce solo voz; no se infieren marcas por palabra.

## Narración por escenas

### 1. Imágenes de origen · 00:00–00:08.829

> Tres imágenes escaneadas con reglas determinan el camino hacia un controlador con lógica difusa funcionando en un microcontrolador.

### 2. OCR a archivo fuente · 00:08.829–00:14.200

> A partir de las imágenes, reconstruimos conceptualmente un archivo de reglas estructurado.

### 3. Vocabulario de las reglas · 00:14.200–00:25.629

> Cada una de las cuatro entradas y cuatro salidas tiene un rango y conjuntos difusos con nombre. Juntas, esas etiquetas describen cómo debe responder el controlador. Hay 48 reglas.

### 4. Generación FIS · 00:25.629–00:41.069

> El archivo de reglas aporta nombres, rangos, etiquetas y reglas. La plantilla de sistema difuso existente aporta los ajustes y las formas de las funciones de pertenencia. El generador combina ambos y actualiza el archivo que describe el sistema difuso.

### 5. Simulación Simulink · 00:41.069–00:47.741

> En paralelo, Simulink ejecuta el modelo del controlador difuso desde el archivo para validar su funcionamiento.

### 6. Tablas C · 00:47.741–01:00.963

> Para programar el microcontrolador, otro script lee directamente el archivo que describe el sistema difuso y convierte las funciones de pertenencia y las referencias a reglas en tablas de C con aritmética de punto fijo.

### 7. Cabecera y firmware · 01:00.963–01:08.467

> La cabecera generada se incluye en el código y se compila junto al sistema de inferencia para cargarse en el microcontrolador.

### 8. Curvas de pertenencia · 01:08.467–01:15.928

> Cada función asigna un grado de pertenencia a cada valor. Las gráficas originales muestran sus formas y solapamientos.

### 9. Aritmética de punto fijo · 01:15.928–01:31.730

> En C, la pertenencia se representa con enteros de cero a mil. Cada regla toma el mínimo de sus entradas; las salidas activas se combinan por máximo. Así, la aritmética de punto fijo conserva la lógica difusa sin necesidad de cálculos de coma flotante.

### 10. Vector de entrada · 01:31.731–01:47.619

> Como ejemplo entra al evaluador un vector ADC seleccionado de diez bits: 585 corresponde a 24 para u te; 512, a 0 para te diferencial; 887, a 18 para te de; y 819, a 8 para e ve.

### 11. Regla 41 · 01:47.619–01:58.899

> Este ejemplo coincide con la regla 41: óptimo, cero, húmedo, alto; sus salidas son medio, rápido, de, hacia. Los identificadores de pertenencia difusa empiezan en uno.

### 12. Salidas del centroide al circuito PIC · 01:58.899–02:31.122

> La desfusificación por centroide devuelve cuatro salidas: ce ese 50, efe ese 80, eme o 16 y efe ene 84. Las entradas llegan al microcontrolador desde cuatro potenciómetros. Las señales para los motores pasan por transistores MOSFET, así que ningún pin del microcontrolador alimenta directamente una carga. Como eme o queda por debajo del umbral, el LED queda apagado. Efe ene supera su umbral y ordena al servomotor situarse en 90 grados. Las salidas de motor son 50 y 80 por ciento.

### Cierre · 02:31.122–02:36.222

La escena final «Lee las reglas. Deja actuar al controlador» y el recorrido LEER → INFERIR → ACTUAR permanecen sin narración.

## Notas de pronunciación y precisión

- La escritura de nombres y variables se conserva en pantalla; la locución usa aproximaciones fonéticas («u te», «te diferencial», «te de», «e ve», «ce ese», «efe ese», «eme o», «efe ene»).
- «De» es la etiqueta literal de la fuente para `Mo`; no sustituirla por «ventilador» en la regla 41 aunque esa interpretación no coincida con el actuador descrito en el README.
- La escena del centroide dice expresamente que los pines PIC no alimentan directamente cargas. El servomotor recibe una orden de 90°, no una afirmación de movimiento medido.
- El vector es ilustrativo y está verificado con el evaluador, no se presenta como lectura de hardware en vivo.

## Notas de producción

- El request contiene las doce tomas activas; las dos frases suplementarias anteriores (`14-fis-labels` y `15-c-table-scale`) ya no forman parte de la voz ni del timeline.
- Los WAV antiguos en inglés y los primeros WAV españoles se conservaron; el nuevo set usa la ruta `assets/voice/es-edited/` para mantener ambos intactos.
- La guía mide 156,222 s, mono a 24 kHz, con ganancia común 0,92. Revisar auditivamente pronunciación, naturalidad y ritmo antes de aprobar una voz o render de entrega.