# Plan de audio — De las imágenes de reglas a un controlador en funcionamiento

## Dirección prevista

- La narración por escenas está en `VOICEOVER.md` y `voiceover-request.json`; adapta el guion en lugar de leer cada rótulo. Kokoro `ef_dora` es la única voz nativa española local disponible y su síntesis actual es provisional; el usuario la percibió poco natural. Revisar otras voces españolas antes de aprobar el audio final.
- Si se aprueba música, una pulsación instrumental medida puede acompañar el corte actual de 156,222 s. Dirección: curiosa y serena, cálida, contenida y ligeramente mecánica/electrónica, con motivo sencillo y elevación armónica gradual. Sin voces, letra, himno corporativo, percusión de tráiler ni efectos de “computadora”. Mantener el pulso natural; no forzar cada edición a la métrica.
- Dejar respirar la apertura bajo el título; dar un pulso sutil al OCR y al vocabulario; distinguir musicalmente la captura de Simulink dentro del mismo fondo; añadir detalle rítmico en la conversión FIS-tablas C y en el punto fijo; abrir la armonía sobre las curvas; mantener ADC y regla 41 precisos; crecer con suavidad al llevar el centroide al PIC; cerrar sin golpe fuerte en la escena «Lee las reglas. Deja actuar al controlador» / LEER → INFERIR → ACTUAR. Mantener continuidad en cortes y pausas.
- La apertura mantiene solo el título principal durante 1,1 s y luego revela el subtítulo; si se añade música, el primer acento debe respetar esa pausa.
- Tics discretos pueden señalar la llegada de valores y las rutas secuenciales de entrada/salida en la escena integrada; un golpe grave y sutil puede señalar la regla y sus salidas. Sin clics falsos, campanillas ni efectos genéricos repetidos.

## Estado actual

- **Estado vigente:** doce tomas nuevas del request, sintetizadas provisionalmente con Kokoro `ef_dora` a `0.95×` y montadas desde `assets/voice/es-edited/`. La guía `renders/voiceover-timing-preview.wav` dura 156,222 s, mono a 24 kHz y con ganancia común 0,92. El corte se reajustó a las duraciones medidas; la escena final conserva 5,1 s sin voz.
- Los WAV ingleses originales y los WAV españoles del corte anterior permanecen intactos. El manifiesto inglés se archiva en `voiceover-assets.en-original.json`; los nuevos textos/duraciones están en `voiceover-assets.json`.
- La síntesis Kokoro usa `/home/marcos/.venvs/hyperframes-audio/bin/python`, el modelo y voces en caché, y `TMPDIR=/home/marcos/.cache/hyperframes/tmp` porque `/tmp` está montado con `noexec` y eSpeak carga desde una ruta temporal. HeyGen no tiene sesión iniciada.
- Las dependencias de MusicGen están instaladas en el entorno Python 3.11, pero la descarga del modelo se detuvo y no se generó música. El modelo oficial [`facebook/musicgen-small`](https://huggingface.co/facebook/musicgen-small) tiene licencia **CC BY-NC 4.0** y está destinado a investigación; confirmar uso no comercial y atribución si se desea retomarlo, o elegir otra fuente permitida.
- La vista previa contiene solo narración: no se añadieron música ni efectos. No generar ni añadir música hasta que el usuario retome esa decisión; no sustituirla silenciosamente por una pista ajena.

Las notas inglesas anteriores describen el corte de origen y se conservan como historial; el estado vigente es la localización española indicada arriba.

## Antes de la vista previa / exportación final

1. Revisar las 12 tomas del guion actualizado en la vista previa y decidir si `ef_dora` suena suficientemente natural; no tratar esta voz como aprobada. Kokoro no ofrece otra voz española en la instalación actual. Para probar una voz española de HeyGen, primero iniciar sesión con `npx hyperframes auth login` y regenerar la narración.
2. Antes de generar con MusicGen, confirmar uso no comercial y atribución CC BY-NC 4.0, o elegir otra fuente musical permitida.
3. Si se retoma la decisión musical, confirmar una pista instrumental; revisar su inicio y frases, medir duración, edición/bucle, sonoridad y pico verdadero. Mantener una sola pista continua en el corte medido.
4. Las doce tomas en español están montadas en sus inicios medidos. La guía independiente se reconstruyó para toda la duración de imagen; no inventar marcas por palabra. Si se agrega música, bajarla bajo la voz y recuperarla suavemente en las pausas de apertura y cierre; ecualizar solo si hace falta para la inteligibilidad.
5. Resolver solo los efectos ligados a acciones que realmente se usen; mantenerlos en su propio carril y alinear cada acento justo después de la acción visible. Conservar los silencios; evitar sonidos genéricos de interfaz/electricidad.
6. Verificar la mezcla final después de exportar con la inspección de audio de HyperFrames. Informarla como medida, no como escuchada, salvo que alguien la escuche.

La adaptación de guion, síntesis provisional y retemporización están completas. La voz requiere aprobación de naturalidad; la música y la exportación final siguen pendientes.