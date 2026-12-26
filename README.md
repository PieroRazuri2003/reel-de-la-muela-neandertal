# La muela neandertal de 59.000 años

Tercer reel de [@estomatologia.pe](https://www.instagram.com/estomatologia.pe/): video vertical de 39 segundos sobre la muela Chagyrskaya 64 y la pregunta «¿dentista neandertal o palillo?».

## Entrega

| Archivo | Qué es |
|---|---|
| [`entrega/reel-muela-neandertal.mp4`](entrega/reel-muela-neandertal.mp4) | Video final: 1080×1920, 30 fps, 39 s, −14 LUFS |
| [`entrega/portada-muela-neandertal.png`](entrega/portada-muela-neandertal.png) | Portada, con el título visible en el recorte 3:4 |
| [`entrega/texto-para-publicar.txt`](entrega/texto-para-publicar.txt) | Texto para Instagram, con fuentes y créditos |
| [`entrega/fuentes.md`](entrega/fuentes.md) | Cada dato con su fuente, y las licencias |

## Cómo rehacer el video

Todo está en `produccion/`. Hace falta Python 3, Node con Playwright (Chromium) y ffmpeg.

```bash
cd produccion
pip install -r requirements.txt
python3 n1.py                      # escenas y textos -> n.html
python3 mix.py                     # voz, música y efectos -> mix.wav
bash render.sh salida1 reel.mp4    # fotogramas y video final (carpeta nueva cada vez)
node cov.js                        # portada.png
```

| Para cambiar | Edita |
|---|---|
| Textos en pantalla, escenas y créditos | `n1.py` |
| Movimientos, transiciones y subtítulos | `n.js` |
| Volumen, música y efectos de sonido | `mix.py` |
| Portada | `cov.html` |
| Pausas entre frases (la voz está en `voz/toma.wav`) | `vox.py` |

- **Capturas de prueba:** `bash shot.sh pruebas1 2.4 15.5 38` guarda la imagen de esos segundos.
- **Tiempos:** las escenas, los subtítulos, la música, los efectos y la duración del video se ajustan solos a la voz (`tiempos.py`). Si cambias la voz, ejecuta `python3 vox.py` antes que `n1.py` y `mix.py`.
- **Grabar voz nueva:** se hace en `produccion/voz/`, con programas y modelos que no están aquí por su tamaño: Supertonic 3 en su versión para [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx/releases) (en `m/tts/`), dos modelos para transcribir (en `m/`), dos para comparar voces (en `voz/med/`) y [wav2vec2 en español](https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-spanish) (en `voz/med/w2v/`), que necesita además `torch`, `torchaudio` y `transformers`. La voz es la número 1 (`sid=1`), la misma de los reels anteriores. Pasos:
  1. `genera.py` graba muchas tomas de cada frase de `textos.json`. La puntuación decide el tono: las exclamaciones alegran la voz, el punto final la hace bajar, y los puntos suspensivos y las comas la frenan.
  2. `voces.py`, `fino.py` y `contorno.py` las miden: errores de dos reconocedores, claridad de cada palabra, sílabas por segundo, melodía, parecido entre voces y si el final baja (una afirmación que sube suena a pregunta).
  3. `escoge.py` elige la mejor combinación. `conmusica.py 02` prueba las tomas de una frase con la música puesta.
  4. `monta.py toma med/elegidas.json .22` une las elegidas en `toma.wav` y `toma.json`.

  Las tomas se usan sin cambiarles el tono ni la velocidad: retocarlas hace que parezcan voces distintas.
- **Recortes de imágenes:** `cut.py`, `merge.py`, `prep.py`, `fix1.py`, `grano.py` y `hombre.py` documentan cómo se prepararon. Los resultados ya están en `as/`. El bastón de `as/nea.png` se añadió aparte. `prep.py` necesita además el modelo IS-Net y la primera página del artículo, que no están aquí.

## Licencias de terceros

- Figuras del estudio: Zubova et al., 2026, PLOS One, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Recortadas, ampliadas, sin rótulos y animadas. [Artículo](https://doi.org/10.1371/journal.pone.0347662).
- Neandertal «Mr. N»: Neanderthal Museum, Mettmann, vía [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Homo_sapiens_neanderthalensis-Mr._N.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Recortado y animado. Las imágenes y los planos que lo usan se comparten con la misma licencia.
- Esqueleto: B. Waterhouse Hawkins, 1863, dominio público.
- Música: «Funkeriffic», Kevin MacLeod, CC0.
- Letras Prata e Inter: SIL Open Font License. El texto de la licencia está junto a cada archivo, en `produccion/fonts/`.

Contenido educativo. No reemplaza la consulta. La voz está generada con IA.
