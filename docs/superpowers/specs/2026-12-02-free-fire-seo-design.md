# Diseño: mejorar la guía de diamantes de Free Fire para búsquedas en Cuba

**Fecha:** 2 de diciembre de 2026

## Intención
Aumentar la claridad y descubribilidad de la guía pública de Free Fire de Tienda El Castillo para jugadores en Cuba, especialmente quienes buscan diamantes de Free Fire LATAM por UID/Player ID.

## Evidencia que motivó el trabajo
Search Console mostró «Google no reconoce esta URL» para la guía de Free Fire, aunque la URL pública responde HTTP 200, es indexable y figura en el sitemap de producción. La auditoría no encontró incidencias técnicas generales. El title y H1 anteriores no mencionaban diamantes.

## Decisión
Actualizar la guía existente y su enlace entrante desde el hub, en lugar de crear otra página o reescribir toda la arquitectura.

## Alcance
- Usar como contenido base la versión actual de la guía publicada, no el HTML viejo del repositorio de desarrollo.
- Alinear title, H1, descripción, metadatos sociales y nombre de WebPage structured data con la intención de diamantes Free Fire en Cuba.
- Mantener canonical y hreflang en la URL pública corta de la raíz.
- Conservar región LATAM, UID/Player ID, seguridad, pagos revisados y reglas reales de Coronas.
- Reemplazar referencias a páginas ausentes de la rama de desarrollo por enlaces a recursos disponibles allí; mejorar el enlace entrante desde el hub.
- Conservar GA4 y el helper PostHog de la página.
- Aplicar la paleta azul/blanco definida para la marca.

## Fuera de alcance
- No modificar ni desplegar el repositorio de producción en esta tarea.
- No cambiar catálogo, precios, paquetes, login, checkout, pagos, Coronas, pedidos, proveedores ni Supabase.
- No generar páginas duplicadas, precios públicos, reseñas, cifras de búsqueda ni promesas de entrega instantánea.
- No garantizar indexación ni posicionamiento.

## Aceptación
- Un solo H1, alineado con el title y contenido de la página.
- Canonical, hreflang, OG URL y WebPage schema apuntan a la ruta corta canónica.
- FAQPage y BreadcrumbList JSON-LD válidos.
- Enlaces relativos solo hacia páginas presentes en la rama de desarrollo.
- Sin precios públicos ni pérdida de medición.
- Los cambios quedan en una PR hacia la rama de desarrollo; producción permanece intacta.
