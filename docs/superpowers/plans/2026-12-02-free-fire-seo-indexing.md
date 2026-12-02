# Implementación SEO: guía de diamantes Free Fire en Cuba

**Estado:** implementado en la rama aislada; PR #13 abierta hacia `work/store-development-20261120`. Publicación en producción autorizada y en preparación selectiva.

## Archivos
- `recargar-free-fire-cuba.html`: se basa en la versión actual de producción y ajusta title, H1, descripción, metadatos sociales, WebPage JSON-LD, fecha de modificación, enlaces disponibles y paleta azul/blanco.
- `recargas-juegos-cuba.html`: cambia el texto del enlace hacia la guía a «Diamantes Free Fire LATAM por UID».
- `assets/posthog.js`: helper idéntico al que ya está publicado; solo se ejecuta en el host público `tiendaelcastillo.github.io`.
- `tests/seo/test_free_fire_guide.py`: nueve pruebas de regresión para title/H1, canonical/hreflang, metadatos sociales, enlaces, región/UID, seguridad, zoom móvil, ausencia de precios públicos y analítica.
- `.github/workflows/seo-guide-tests.yml`: ejecuta la suite Python al actualizar ramas SEO y al abrir/actualizar PR hacia desarrollo.
- Esta documentación.

## Criterios cubiertos
- Title: «Diamantes Free Fire en Cuba por ID | Tienda El Castillo».
- H1 único: «Cómo recargar diamantes de Free Fire desde Cuba por ID».
- Canonical, hreflang y Open Graph URL conservan la URL pública corta en la raíz.
- WebPage, FAQPage y BreadcrumbList JSON-LD permanecen como JSON válido.
- La guía conserva Free Fire LATAM, UID/Player ID, no compartir contraseña, pagos revisados y tratamiento distinto de Coronas ya acreditadas.
- Los enlaces de la guía en desarrollo apuntan a páginas existentes en esa rama; el hub añade un enlace entrante descriptivo.
- No se muestran precios y no se modifican funciones comerciales ni Supabase.
- Estilo de la guía ajustado a azul y blanco; no se añadieron imágenes pesadas.

## Verificación
- 18 comprobaciones estáticas contra el contenido real de los archivos de la rama: todas pasaron.
- Se añadieron nueve pruebas Python; la suite se ejecutará mediante GitHub Actions antes de integrar.
- El archivo de analítica de la rama coincide exactamente con el helper publicado en producción.
- No se realizaron compras de prueba ni llamadas de escritura a Supabase.

## Publicación
- Integrar primero el PR en `work/store-development-20261120`.
- Migrar solo la guía y el enlace del hub al repositorio `TiendaElCastillo/tiendaelcastillo.github.io`, adaptando la navegación para conservar los enlaces que sí existen en producción.
- No reemplazar sitemap ni robots.txt: la guía ya aparece en el sitemap de producción.
- Después de publicar, inspeccionar la URL en Search Console y solicitar indexación. Google decide si la indexa y qué posición alcanza.
