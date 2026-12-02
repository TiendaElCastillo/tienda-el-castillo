# Implementación SEO: guía de diamantes Free Fire en Cuba

**Estado:** implementado en una rama aislada; PR #13 abierta hacia `work/store-development-20261120`. No publicado en producción.

## Archivos
- `recargar-free-fire-cuba.html`: se basa en la versión actual de producción y ajusta title, H1, descripción, metadatos sociales, WebPage JSON-LD, fecha de modificación, enlaces disponibles y paleta azul/blanco.
- `recargas-juegos-cuba.html`: cambia el texto del enlace hacia la guía a «Diamantes Free Fire LATAM por UID».
- `assets/posthog.js`: copia el helper de analítica usado por la guía de producción; el propio script solo se ejecuta en el host público `tiendaelcastillo.github.io`.
- `tests/seo/test_free_fire_guide.py`: ocho pruebas de regresión para title/H1, canonical/hreflang, metadatos sociales, enlaces, región/UID, seguridad, ausencia de precios públicos y analítica.
- Esta documentación.

## Criterios cubiertos
- Title: «Diamantes Free Fire en Cuba por ID | Tienda El Castillo».
- H1 único: «Cómo recargar diamantes de Free Fire desde Cuba por ID».
- Canonical, hreflang y Open Graph URL conservan la URL pública corta en la raíz.
- WebPage, FAQPage y BreadcrumbList JSON-LD permanecen y son JSON válido.
- La guía conserva Free Fire LATAM, UID/Player ID, no compartir contraseña, pagos revisados y tratamiento distinto de Coronas ya acreditadas.
- Los enlaces relativos se limitan a páginas que existen en esta rama (hub y guía de Mobile Legends); el hub añade un enlace entrante descriptivo.
- No se muestran precios y no se modifican funciones comerciales ni Supabase.
- Estilo de la guía ajustado a azul y blanco; no se añadieron imágenes pesadas.

## Verificación realizada
- 17 comprobaciones estáticas contra el contenido real de los archivos de la rama: todas pasaron.
- Los tres bloques JSON-LD se analizaron como JSON válido.
- El asset `castle-logo.webp`, el hub, la guía de Mobile Legends y el helper PostHog existen en la rama.
- Se añadió la suite Python de ocho pruebas, pero no se ejecutó localmente durante esta sesión. No afirmar que la suite pasó.
- El repositorio no reportó workflows ni checks CI para el head de esta PR.
- No se realizaron compras de prueba ni llamadas de escritura a Supabase.

## Próximo paso de publicación
Revisar e integrar primero en desarrollo. Para producción, migrar únicamente los archivos aprobados al repo `TiendaElCastillo/tiendaelcastillo.github.io`, conservando los archivos y enlaces actuales. La URL de Free Fire ya está en el sitemap de producción, por lo que no hay que reemplazar el sitemap ni editar robots.txt. Después de publicar, inspeccionar la URL en Search Console y solicitar indexación. Google decide si la indexa y qué posición alcanza.
