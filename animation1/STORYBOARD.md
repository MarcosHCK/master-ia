# De las imágenes de reglas a un controlador en funcionamiento — Guion gráfico

Los rangos de fotogramas son desde cero y semiabiertos, a 30 fps. El corte español actualizado dura 4.686,66 fotogramas equivalentes / 156,222 s (2:36.222). Hay doce tomas de Kokoro (`ef_dora`, 0,95×), con voz provisional pendiente de aprobación de naturalidad; los WAV ingleses y españoles anteriores siguen intactos. La escena final de 5,1 s permanece en silencio.

| Escena | Imagen / narración | Fuente / transición |
| --- | --- | --- |
| Apertura y OCR | Las capturas originales aparecen durante la narración; después, la escena conceptual de OCR y archivo fuente. | `assets/screenshots/rules1.png`, `rules2.png`, `rules3.png`; no se representa una interfaz capturada. |
| Vocabulario | Se presentan cuatro entradas y cuatro salidas con rangos y etiquetas en español; se conservan los nombres de variables. | Declaraciones de `system.rules` / FIS. |
| Generación | `system.rules` + plantilla FIS existente → validar/vincular etiquetas y conservar formas → índices FIS de la regla 41; captura separada de Simulink; después, validación/escalado de la FIS → registros C y arreglo de reglas indexado → inclusión desde `fuzzy.c`. | Captura original `assets/screenshots/simulink-model.jpg`; valores del generador/cabecera. Los ID de pertenencia empiezan en 1; la regla 41 se guarda en `fuzzy_rules[40]`, índice C desde 0. Simulink es independiente de la generación de tablas C. |
| Pertenencia y punto fijo | Las gráficas originales UT y Tdiff dan paso a la explicación de aritmética entera. | Gráficas originales y lógica de `fuzzy.c`. |
| Vector de entrada | Vector ADC de ejemplo verificado por el evaluador; no se afirma que sea una lectura en vivo. | Ejemplo ilustrativo. |
| Regla 41 | La explicación en español acompaña la fila 41 original sin modificar. | Fila de `rules3.png`. |
| Circuito del centroide | Las salidas calculadas se relacionan con los motores, LED y servomotor; no se afirma una prueba física. | Esquema PIC documentado y vector ilustrativo. |
| Cierre | Tarjeta final independiente de 5,1 s sin narración. | «Lee las reglas. Deja actuar al controlador.»; LEER → INFERIR → ACTUAR; sin llamada promocional ni logotipo. |

## Entrega de recursos

- `assets/screenshots/rules1.png`, `rules2.png`, `rules3.png`: capturas fuente suministradas, preservadas byte a byte.
- `assets/screenshots/simulink-model.jpg`: captura Simulink original, preservada.
- `assets/models/report.slx`: modelo fuente preparado; el límite inferior del control UT sigue siendo distinto del rango UT de la FIS.
- `assets/mfs/*.png`: gráficas de pertenencia originales, copiadas sin cambios.
