# Diseño: mejorar la guía de diamantes de Free Fire para búsquedas en Cuba

**Fecha:** 2 de diciembre de 2026

## Intención
Aumentar la posibilidad de que Google descubra y entienda la guía pública de Free Fire de Tienda El Castillo para jugadores en Cuba. Search Console actualmente muestra «Google no reconoce esta URL», aunque la URL publicada responde HTTP 200, es indexable y está listada en el sitemap.

## Alcance y límites
- Trabajar primero en una rama aislada del repositorio de desarrollo.
- Tomar como base el contenido actual de producción de `recargar-free-fire-cuba.html`, no el HTML antiguo de la rama de desarrollo.
- Alinear el title y el único H1 con la intención «diamantes Free Fire en Cuba por ID/UID».
- Conservar la explicación real del servicio LATAM, los pasos de compra, la seguridad y la revisión de pagos.
- Mejorar los enlaces internos hacia las guías de pagos y seguimiento, sin eliminar los enlaces existentes.
- Mantener paquetes, precios, catálogo, login, checkout, pagos, Coronas, pedidos y Supabase fuera del alcance.
- No publicar directamente en producción. La integración final requiere una revisión posterior.

## Enfoques considerados
1. **Rehacer todo el SEO y generar más páginas:** descartado; aumentaría el riesgo de contenido duplicado y no aborda el problema concreto de indexación.
2. **Cambiar solo el título:** demasiado limitado; deja sin comprobar enlaces internos y conserva el HTML antiguo del repositorio de desarrollo.
3. **Actualizar solo la guía existente con el HTML de producción actual, title/H1 precisos, enlaces contextuales y pruebas:** elegido por ser acotado, verificable y reversible.

## Criterios de aceptación
- Title y H1 incluyen «diamantes», «Free Fire» y «Cuba» sin repetición artificial.
- Existe un solo H1.
- Canonical y Open Graph apuntan a la URL pública corta en la raíz.
- La guía enlaza al hub, pagos y seguimiento con textos descriptivos.
- Se preservan región LATAM, UID, seguridad, métodos y revisión de pago; no se introducen precios ni promesas no verificadas.
- Las pruebas automáticas verifican estos requisitos.
- La rama no modifica la tienda pública ni Supabase.
