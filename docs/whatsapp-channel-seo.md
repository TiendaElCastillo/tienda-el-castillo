# Canal oficial de WhatsApp: SEO y lanzamiento

## Página preparada
- Archivo: `canal-whatsapp-tienda-el-castillo.html`
- URL canónica prevista en producción: https://tiendaelcastillo.github.io/canal-whatsapp-tienda-el-castillo.html
- Canal oficial: https://whatsapp.com/channel/0029Vb8tq5vGufJ4yLhEcS0X
- La página no modifica autenticación, catálogo, precios, pagos, Coronas, pedidos ni Supabase.

## Paso necesario al integrar en producción
El sitemap de esta rama de desarrollo contiene rutas antiguas bajo `/tienda-el-castillo/`. No se modifica para no sustituir por error el sitemap más reciente de producción. Al migrar esta página al repositorio de producción:
1. Copiar el HTML a la raíz del repositorio de producción.
2. Añadir la URL canónica a su sitemap.xml actual, conservando las demás URLs.
3. Añadir un enlace visible desde la portada/aviso público de mantenimiento y desde el pie de página cuando proceda.
4. Añadirla a llms.txt si se mantiene ese archivo en producción.
5. Inspeccionar la URL en Google Search Console y solicitar indexación después de verificarla publicada.

## Perfil recomendado para WhatsApp
Nombre sugerido: **Tienda El Castillo | Recargas de juegos en Cuba**

Descripción sugerida:
> Canal oficial de Tienda El Castillo para jugadores en Cuba. Publicamos avisos de la tienda, novedades de recargas por ID, información útil de Free Fire y otros juegos, y anuncios de actividades de la comunidad. Sigue el canal para recibir las novedades oficiales.

Imagen: usar el logo/emblema original de Tienda El Castillo, cuadrado y legible; no usar imágenes generadas ni logos de juegos como identidad del canal.

## Ritmo editorial sugerido
Mantener una frecuencia sostenible de 3 publicaciones útiles por semana:
- Una recomendación práctica para jugadores (por ejemplo, cómo localizar o comprobar el ID, o cómo identificar la región correcta).
- Un aviso real de la tienda (servicio, novedad o cambio confirmado).
- Una publicación de comunidad (pregunta o encuesta sobre juegos/intereses).
Publicar promociones o torneos solo cuando estén confirmados. Responder a la actividad de forma natural; no comprar seguidores, reacciones ni realizar intercambios artificiales.

## Por qué se prepara así
WhatsApp indica que las personas pueden encontrar canales mediante enlaces externos, compartiendo canales en la aplicación y navegando en el directorio. Su documentación sobre recomendaciones menciona la información del canal, las publicaciones, los seguidores, las reacciones, la frecuencia, la similitud temática, la ubicación/idioma y la actividad de los usuarios. La página web aporta una referencia pública enlazable; no garantiza una recomendación.


## Estado verificado en producción (02-12-2026)
- La portada de producción ya incluye la URL del canal en `Organization.sameAs` y varios enlaces visibles de invitación.
- La portada también contiene la sección de comunidad y el CTA «Unirme al canal oficial».
- El archivo `llms.txt` ya menciona que el canal publica novedades y no sustituye el soporte, pero no incluye el enlace directo al canal.
- El sitemap de producción todavía no contiene una página específica del canal.

Por eso esta nueva página no sustituye los enlaces existentes: añade una URL pública dedicada, con información clara y un enlace directo. En la migración, añadir la URL de la página al `llms.txt` y conservar los enlaces actuales de la portada.
