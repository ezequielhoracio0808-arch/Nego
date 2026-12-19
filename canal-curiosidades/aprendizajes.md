# Qué funciona en Dato Oculto

Se actualiza cada vez que se analizan las visitas (paso 1b de `DIARIO.md`) y **manda al escribir los guiones** (paso 3).
Datos de cada vídeo en `rendimiento.json`. Para verlos: `python3 tools/rendimiento.py informe`.

## Cómo se decide
- Se compara cada Short con los demás por **visitas por hora** (a partir de 48 h publicado) y por **% visto**
  (porcentaje medio del Short que se ve; por encima del 100 % significa que lo repiten).
- Una regla solo se cambia si el patrón se repite: **al menos 2 vídeos en cada lado y una diferencia de un 30 % o más**.
  Si no, se apunta como *indicio* y se sigue probando.
- **De cada 3 Shorts, 2 siguen la receta ganadora y 1 prueba una sola cosa nueva** (otro tipo de gancho, otra categoría,
  otra duración...). Así se aprende sin perder visitas.

## Receta actual de los Shorts
*Estado: hipótesis de vidIQ (27/11) + datos del canal (30/11 capturas; 4/12 analítica de vidIQ, 7 Shorts).*
0. **REGLA (confirmada el 4/12): «PROHIBIDO» o «PROHIBIDA» en el título siempre que sea verdad.** Con ella: Monte Athos
   1.503 y serpientes 1.231 visitas; sin ella, la mediana es 332 (Okunoshima 465, Miyajima 332, Baarle 279).
   La excepción es Lanjarón («En este pueblo **de España** se PROHIBIÓ MORIR»): 1 visita en 89 h. Seguramente pesa
   «de España», con un público latinoamericano (ver «Público»).
0b. **NUEVO (4/12): nada de «España» ni de lugares «de España» en el título** (indicio, 1 vídeo: Lanjarón).
0c. **NUEVO (4/12): el Short tiene 2 días.** Casi todas las visitas llegan en las primeras 48 h (Athos: 1.400 a las
   39 h y 1.503 a las 137 h; Okunoshima: 459 a las 50 h y 465 a las 148 h). Lo que no despega en 2 días ya no despega.
   Por eso se comparan las visitas totales, no las visitas por hora.
1. **Gancho:** el dato más sorprendente en la primera frase, en menos de 3 segundos y sin presentarse.
   Por ejemplo: «En este pueblo de España se prohibió morir».
2. **Duración:** de 28 a 35 segundos. Los Shorts de misterios que más superan a su canal duran unos 28 s.
3. **Título:** «El lugar / pueblo / isla donde…», con 1 a 3 palabras en MAYÚSCULAS y 1 emoji al final, más `#shorts`.
4. **Tema:** lugares prohibidos o extraños. La búsqueda «lugares prohibidos» tiene 112.000 al mes y
   «… que no puedes visitar» sube un 81 %.
5. **Final:** una pregunta corta para que comenten («¿Irías?», «¿Vivirías aquí?»).

## Receta actual de los vídeos largos
*Estado: hipótesis sacadas de vidIQ (27/11) y del vídeo de Duodedos sobre monetizar sin mostrar la cara.*
1. **Duración:** 8–10 minutos al día. A partir de 8 min caben anuncios a mitad del vídeo, y las 4.000 horas solo cuentan en vídeos largos.
2. **Formato:** una lista de 5–7 elementos del mismo tema, de menos a más, con un capítulo por elemento.
3. **Título:** «N LUGARES / ANIMALES … que …», con la búsqueda principal dentro («lugares prohibidos del mundo»).
4. **Domingo:** recopilación de 25–30 min con los 3 vídeos de la semana con más visitas por hora.
5. **Miniatura:** 2 líneas que complementen el título (no lo repitan) y una foto con un sujeto claro.

## Público (30/11)
- **Latinoamericano:** Argentina 30 %, Estados Unidos 18 % (seguramente hispanohablantes), México 2 %. Hombres el 64 %;
  de 25 a 54 años el 64 %. **No uses referencias que solo entienda alguien de España** («un enchufe de casa en España»,
  «como de Madrid a Barcelona»). Usa comparaciones universales y, cuando se pueda, ejemplos de Latinoamérica.
- **Vídeos largos:** el de los 11 lugares solo tuvo 2 visitas en 42 h y salió con un fotograma automático como
  miniatura, porque YouTube rechazó la propia (seguramente el canal no está verificado). De momento las visitas vienen
  de los Shorts: cada Short debe enlazar a su vídeo largo como «vídeo relacionado» (eso lo hace el usuario en YouTube Studio).

## Indicios (4/12)
- **Actualidad / el porqué de algo conocido.** «¿Por qué se llama BLACK FRIDAY? No es lo que crees» (pregunta, tema del
  momento) llegó a 1.208 visitas: el tercer mejor sin decir «prohibido». Hay que probar más temas del momento y
  efemérides (1 vídeo: sigue siendo indicio).
- **El % visto no predice las visitas:** Okunoshima se vio un 165 % (en bucle) y se quedó en 465; Athos, un 54 %, y llegó a 1.503.
  Manda el título y el tema (lo que hace que alguien pare a mirarlo).

## Indicios (19/12)
- **Ojo con los títulos reales.** Tres Shorts subidos a mano el 27/11 tienen en YouTube el título por defecto
  «27 de noviembre de 2026», no el de `publicaciones.json`: Black Friday (2y9gnmsVl1k, 1.211 visitas), Miyajima
  (Gm8pKbUEORQ, 333) y Longyearbyen (DtU3eq9mbYQ). Así que el indicio de «pregunta / actualidad» del 4/12 no mide el
  título: Black Friday llegó a 1.211 **sin título**, solo con el vídeo. Con títulos reales, «PROHIBIDO» sigue ganando:
  Athos 1.515 y serpientes 1.250 frente a Okunoshima 468 y Baarle 283.
- **Lo que frena el canal es publicar, no el contenido.** Del 30/11 al 19/12 no salió nada (vidIQ pide verificar
  YouTube y el paquete para subir a mano sigue sin subir). Los Shorts dan 300–1.500 visitas cada uno; sin publicar no hay nada.

## Pruebas pendientes (una cada 3 Shorts)
- [en curso] Animales con «¿Sabías que…?»: Short de la medusa inmortal (borrador del 30/11).
- [cerrada, 4/12] Voz mexicana (es_MX «ald»): el usuario la escuchó y prefiere la de los primeros vídeos
  (es_ES «davefx», con el audio de siempre). No volver a cambiar la voz sin preguntarle.
- [ ] Gancho en forma de pregunta frente a afirmación.
- [ ] Shorts más cortos (unos 25 s) frente a 35 s.
- [ ] Serie numerada: «Lugares prohibidos del mundo #1, #2…».
- [ ] Título sin emoji.

## Historial de análisis
| Fecha | Vídeos con datos | Qué se vio | Qué se cambió |
|---|---|---|---|
| 27/11/2026 | 0 | Primeros vídeos programados para el 28/11 | Receta inicial (hipótesis) |
| 30/11/2026 | 5 (capturas del usuario) | Con «PROHIBIDO» en el título: 36–46 visitas/h; sin él: 9–15. Vídeo largo: 2 visitas. Público: Argentina 30 %, EE. UU. 18 % | Regla provisional: «PROHIBIDO» en el título cuando sea verdad. Nada de referencias solo de España |
| 04/12/2026 | 7 Shorts y 1 vídeo (analítica de vidIQ) | PROHIBIDO: 1.503 y 1.231 frente a una mediana de 332. Lanjarón («de España»): 1 visita. Black Friday (actualidad, pregunta): 1.208. Los Shorts se paran a las 48 h. Vídeo largo: 2 visitas, 7 % visto | PROHIBIDO pasa a regla; nada de «España» en el título; se comparan visitas totales; probada la voz mexicana y descartada (el usuario prefiere la original) |
| 19/12/2026 | 8 Shorts y 1 vídeo (analítica de vidIQ, con los 20 créditos diarios) | Casi igual que el 4/12: los Shorts no crecen pasadas las 48 h (Athos 1.503 → 1.515). Vídeo largo: 3 visitas, 7 % visto. 3 Shorts tienen de título «27 de noviembre de 2026». Nada publicado desde el 30/11 | Ninguna regla nueva. Corregido el indicio de Black Friday (no tenía título). Enlace de Longyearbyen añadido |
