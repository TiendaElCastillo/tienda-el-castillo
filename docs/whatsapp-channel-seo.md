# Canal oficial de WhatsApp: SEO y lanzamiento

## Página preparada
- Archivo: `canal-whatsapp-tienda-el-castillo.html`
- URL canónica prevista en producción: https://tiendaelcastillo.github.io/canal-whatsapp-tienda-el-castillo.html
- Canal oficial: https://whatsapp.com/channel/0029Vb8tq5vGufJ4yLhEcS0X
- La página no modifica autenticación, catálogo, precios, pagos, Coronas, pedidos ni Supabase.

## Identidad oficial del canal: no modificar
El usuario ya definió el nombre y la descripción del canal. No son propuestas ni deben sustituirse por textos alternativos.

**Nombre exacto del canal:**
> Tienda El Castillo 🏰

**Descripción exacta aprobada:**

```text
🏰 Tienda El Castillo | Recargas Gamer Cuba

Tu espacio de novedades y recargas de videojuegos en Cuba. Free Fire, Blood Strike, Mobile Legends, Arena Breakout y PUBG Mobile.

Ofertas, avisos y novedades de nuestra tienda. Compra y consulta tu catálogo desde nuestra web.

🔒 Nunca compartas la contraseña de tu cuenta de juego.

🏰 ¡Bienvenidos a Tienda El Castillo!

¡La comunidad gamer cubana tiene un nuevo lugar para realizar sus recargas!

🎮 Juegos disponibles:

🔥 Free Fire ⚔️ Blood Strike 💎 Mobile Legends 🎯 Arena Breakout 🪖 PUBG Mobile

💳 Formas de pago:

Transferencia CUP.

Saldo móvil.

USDT.

Saldo de nuestra billetera interna.

🛡️ Tu seguridad importa: No te pediremos la contraseña de tu juego. Comprobamos los datos necesarios para la recarga y podrás consultar el estado de tus pedidos desde tu cuenta.

Dudas : +5351884050

🛒 Nuestra tienda: https://tiendaelcastillo.github.io/

Este canal será nuestro espacio para compartir novedades, productos destacados, ofertas y avisos importantes.

¡Gracias por formar parte de esta comunidad! 🏰❤️
```

No cambiar el nombre, no resumir ni reescribir la descripción y no realizar cambios en el perfil del canal desde esta tarea.

## Paso necesario al integrar en producción
El sitemap de esta rama de desarrollo contiene rutas antiguas bajo `/tienda-el-castillo/`. No se modifica para no sustituir por error el sitemap más reciente de producción. Al migrar esta página al repositorio de producción:
1. Copiar el HTML a la raíz del repositorio de producción.
2. Añadir la URL canónica a su sitemap.xml actual, conservando todas las URLs existentes.
3. Añadir un enlace visible desde la portada y desde el pie de página cuando proceda, sin duplicar CTAs que ya funcionan.
4. Añadir la URL de la página a `llms.txt` si se mantiene ese archivo en producción; conservar la referencia actual al canal.
5. Inspeccionar la URL en Google Search Console y solicitar indexación después de verificar que está publicada y responde correctamente.

## Descubribilidad del canal: qué sí sabemos
- WhatsApp describe los canales como un formato público de difusión unidireccional y permite descubrirlos en su directorio.
- WhatsApp permite compartir enlaces a canales dentro y fuera de la aplicación.
- WhatsApp explica que puede recomendar canales considerando datos generales como el país o el idioma.
- Meta anunció en junio de 2025 los canales promocionados como una opción pagada para aumentar visibilidad en el directorio.

La página web, los enlaces externos y las publicaciones útiles ayudan a que las personas encuentren el canal, pero no garantizan que WhatsApp lo recomiende ni que aparezca en una posición concreta. No comprar seguidores, reacciones ni realizar intercambios artificiales.

Fuentes oficiales:
- Directorio de canales: https://www.whatsapp.com/channels
- Compartir enlaces de canales: https://faq.whatsapp.com/305393838527652/
- Privacidad y funcionamiento de canales: https://www.whatsapp.com/legal/channels-privacy-policy/
- Canales promocionados (Meta, 16 de junio de 2025): https://about.fb.com/news/2025/06/helping-you-find-more-channels-businesses-on-whatsapp/

## Ritmo editorial sugerido
Mantener una frecuencia sostenible, por ejemplo 2 o 3 publicaciones útiles por semana:
- Una recomendación práctica para jugadores (por ejemplo, cómo localizar o comprobar el ID o cómo identificar la región correcta).
- Un aviso real de la tienda (servicio, novedad o cambio confirmado).
- Una publicación de comunidad (pregunta o encuesta sobre juegos/intereses).

Publicar promociones o torneos solo cuando estén confirmados. El ritmo editorial es una sugerencia de trabajo; no modifica automáticamente el canal ni programa publicaciones.

## Estado verificado en producción (02-12-2026)
- La portada de producción ya incluye la URL del canal en `Organization.sameAs` y enlaces visibles de invitación.
- La portada también contiene la sección de comunidad y el CTA «Unirme al canal oficial».
- El archivo `llms.txt` ya explica que el canal publica novedades y no sustituye el soporte, pero no incluye el enlace directo.
- El sitemap de producción todavía no contiene una página específica del canal.
- El archivo `assets/castle-logo.webp` referenciado por la landing existe tanto en el repositorio de desarrollo como en el de producción.

La nueva página no sustituye los enlaces existentes: añade una URL pública dedicada, con información clara y un enlace directo. Al migrarla, añadir su URL al sitemap y a `llms.txt`, conservando las referencias y enlaces actuales de la portada.
