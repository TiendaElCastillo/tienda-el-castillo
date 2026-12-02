# Mejora SEO de la guía de Free Fire Implementation Plan

> **For agentic workers:** implement this plan task-by-task; steps use checkbox syntax for tracking.

**Goal:** mejorar la relevancia y descubribilidad de la guía existente de Free Fire para búsquedas de diamantes desde Cuba, sin tocar el flujo comercial.

**Architecture:** reemplazar en la rama de desarrollo el documento antiguo por la versión HTML actual de producción y aplicar cambios mínimos de metadata, H1 y enlaces internos. Una prueba Python estándar comprobará las condiciones SEO y el alcance del contenido.

**Tech Stack:** HTML estático; Python 3 estándar library (`unittest` y `html.parser`); GitHub Pages en el futuro despliegue.

**Spec:** `docs/superpowers/specs/2026-12-02-free-fire-seo-design.md`

## Global Constraints

- Sitio público canónico: `https://tiendaelcastillo.github.io`.
- Trabajar en `seo/free-fire-guide-indexing-20261202`, con base `work/store-development-20261120`.
- No modificar ni publicar en el repositorio de producción.
- No cambiar catálogo, precios, paquetes, checkout, autenticación, pagos, Coronas, pedidos, proveedor ni Supabase.
- No mostrar precios o paquetes antes del inicio de sesión.
- No inventar volumen de búsqueda, reseñas, rankings, entregas instantáneas ni disponibilidad.
- Conservar estilo azul claro/blanco, página ligera y compatibilidad móvil.

## Review Focus

- URL pública canónica: nunca conservar las rutas antiguas `/tienda-el-castillo/`.
- Región: Free Fire debe seguir indicando LATAM.
- Identificador: usar UID/Player ID, nunca contraseña.
- Pagos: distinguir Coronas acreditadas (compra automática) de transferencias/CUP, saldo móvil y USDT sujetos a revisión.
- Descubrimiento: texto descriptivo y enlaces útiles, sin sobreoptimización ni páginas duplicadas.

---

### Task 1: Añadir pruebas de regresión de la guía

**Files:**
- Create: `tests/seo/test_free_fire_guide.py`
- Test target: `recargar-free-fire-cuba.html`

**Interfaces:**
- La prueba lee el HTML de la raíz del repositorio y analiza títulos, H1, canonical, metadata y enlaces con la biblioteca estándar.

- [ ] **Step 1: Escribir pruebas** para title/H1 de diamantes Free Fire en Cuba, un solo H1, canonical/OG cortos, enlaces al hub/pagos/estado y contenido seguro (LATAM, UID, sin contraseñas ni precios públicos).
- [ ] **Step 2: Ejecutar en la versión antigua de la rama** con `python -m unittest tests/seo/test_free_fire_guide.py -v`.
- [ ] **Step 3: Confirmar RED** por los motivos esperados: canonical antiguo y title/H1 sin diamantes.
- [ ] **Step 4: Mantener las pruebas independientes de red y de dependencias externas.**

### Task 2: Actualizar la guía con la versión oficial actual

**Files:**
- Modify: `recargar-free-fire-cuba.html`, `recargas-juegos-cuba.html`\n- Create: `assets/posthog.js` (current measurement helper used by the guide)
- Documentation already created: `docs/superpowers/specs/2026-12-02-free-fire-seo-design.md`

**Interfaces:**
- La fuente de contenido es `main` del repositorio `TiendaElCastillo/tiendaelcastillo.github.io`, archivo `recargar-free-fire-cuba.html`.
- La canonical final es `https://tiendaelcastillo.github.io/recargar-free-fire-cuba.html`.

- [ ] **Step 1: Ajustar title** a «Diamantes Free Fire en Cuba por ID | Tienda El Castillo».
- [ ] **Step 2: Ajustar el H1** a «Cómo recargar diamantes de Free Fire desde Cuba por ID».
- [ ] **Step 3: Actualizar canonical, hreflang, Open Graph URL y breadcrumbs** para la ruta raíz corta.
- [ ] **Step 4: Añadir un enlace contextual** a `como-pagar-recargas-juegos-cuba.html` y conservar el enlace a `consultar-estado-recarga-cuba.html`, el hub y la fuente oficial del ID.
- [ ] **Step 5: Ejecutar las pruebas y revisar diff** para comprobar que el cambio no alteró flujo comercial, precios o condiciones de pago.
- [ ] **Step 6: Verificar sitemap y robots en el destino base**; ambos deben seguir apuntando a las URLs canónicas de producción.
- [ ] **Step 7: Crear una PR hacia `work/store-development-20261120`**, sin fusionarla ni desplegar en producción.

## Verificación final

- Ejecutar `python -m unittest tests/seo/test_free_fire_guide.py -v`.
- Revisar el diff completo y confirmar que solo se añadieron documentación/prueba y se reemplazó la guía dentro de la rama.
- Inspeccionar title, H1, canonical, hreflang, OG, JSON-LD, sitemap links and all internal href targets.
- Aclarar que la indexación solo podrá solicitarse tras integrar y publicar los cambios; no hay garantía de indexación o ranking.
