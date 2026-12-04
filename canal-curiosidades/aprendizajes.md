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
*Estado: hipótesis de vidIQ (27/11) + primeros datos del canal (30/11, capturas de YouTube Studio).*
0. **NUEVO (30/11, regla provisional): «PROHIBIDO» o «PROHIBIDA» en el título siempre que sea verdad.** Los Shorts que lo
   llevan van a 36–46 visitas por hora (Monte Athos con 1.400 visitas; serpientes con 1.200); los que no, a 9–15
   (Okunoshima con 459; Baarle con 229). Pueden valer otras palabras del mismo tipo («NADIE puede», «NUNCA»).
   Hay pocos datos: se confirma o se quita en los próximos análisis.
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

## Pruebas pendientes (una cada 3 Shorts)
- [en curso] Animales con «¿Sabías que…?»: Short de la medusa inmortal (borrador del 30/11).
- [en curso] Voz mexicana (es_MX «ald»), pedida por el usuario el 1/12: todo lo producido desde el 4/12 la usa. Comparar
  visitas por hora y % visto con los Shorts de la voz de España (hasta el 30/11).
- [ ] Gancho en forma de pregunta frente a afirmación.
- [ ] Shorts más cortos (unos 25 s) frente a 35 s.
- [ ] Serie numerada: «Lugares prohibidos del mundo #1, #2…».
- [ ] Título sin emoji.

## Historial de análisis
| Fecha | Vídeos con datos | Qué se vio | Qué se cambió |
|---|---|---|---|
| 27/11/2026 | 0 | Primeros vídeos programados para el 28/11 | Receta inicial (hipótesis) |
| 30/11/2026 | 5 (capturas del usuario) | Con «PROHIBIDO» en el título: 36–46 visitas/h; sin él: 9–15. Vídeo largo: 2 visitas. Público: Argentina 30 %, EE. UU. 18 % | Regla provisional: «PROHIBIDO» en el título cuando sea verdad. Nada de referencias solo de España |
