# AGENTS.md — Tienda El Castillo

## Identidad y objetivo
Tienda El Castillo es una tienda digital de recargas de juegos por ID para clientes en Cuba. La web pública es https://tiendaelcastillo.github.io. El dueño no es programador: explica todo en español, paso a paso, sin jerga innecesaria.

## Repositorios: no confundir
- PRODUCCIÓN: `TiendaElCastillo/tiendaelcastillo.github.io`, rama `main`, GitHub Pages en https://tiendaelcastillo.github.io.
- DESARROLLO: `TiendaElCastillo/tienda-el-castillo`, rama `work/store-development-20261120`.
- No editar directamente producción/main. Trabajar en rama de tarea dentro del repositorio de desarrollo y abrir PR.
- La tienda pública está en mantenimiento temporal (PR #87, merge commit `38ca626598a5988f263492c26e2c3555fa8d216a`). Los clientes son dirigidos al canal oficial https://whatsapp.com/channel/0029Vb8tq5vGufJ4yLhEcS0X y se les informa que las recargas siguen activas manualmente. No retirar el mantenimiento sin autorización del dueño.

## ALERTA CRÍTICA: Supabase
- Producción: proyecto `Tienda-El-Castillo`, ref `kfllglkfncebpknnugnx`.
- Staging independiente: `Tienda-El-Castillo-Pruebas`, ref `kmotmgpzmeooznyymcxl`.
- La rama de desarrollo aún contiene la URL de Supabase de PRODUCCIÓN. El README lo advierte. Abrir la app local, iniciar sesión o ejecutar checkout puede escribir datos reales.
- No iniciar operaciones de escritura ni ejecutar pruebas de pedidos, pagos, wallet, depósitos, comprobantes o recargas hasta cambiar la configuración de desarrollo a staging, desplegar las migraciones/funciones necesarias y comprobar el aislamiento.
- El esquema de staging estaba incompleto al 30-11-2026; faltaban tablas y funciones presentes en producción. No asumir que está listo solo porque el proyecto está ACTIVE_HEALTHY.

## Reglas de seguridad
- Por defecto, solo auditoría de lectura y pruebas locales estáticas.
- No crear pedidos reales, aprobar/rechazar pagos, reservar saldo del proveedor, lanzar recargas, modificar producción, ejecutar migraciones de producción ni desplegar sin autorización explícita para esa acción concreta.
- No fusionar PR ni publicar `main` sin autorización explícita del dueño.
- No force-push, borrar ramas ni usar `git reset --hard`, `git clean` o comandos destructivos.
- Mantener OmniRush en modo Guarded; no activar Full Permissions.
- No incluir ni revelar `.env`, service_role, claves de proveedor, tokens de sincronización, contraseñas, comprobantes ni datos privados de clientes. No pegar secretos en prompts o archivos. Revisar archivos rastreados antes de cada commit.
- Nunca inventar pruebas completadas; distinguir prueba local, staging y producción.

## Arquitectura
Frontend estático GitHub Pages, aplicación principal en `index.html`, assets en `assets/`, service worker `sw.js`. Supabase aporta Auth, Postgres, Storage, RLS, RPC y Edge Functions. La integración actual del proveedor está separada en funciones de validación, lectura, sincronización y envío de pedidos.

## Negocio y reglas vigentes
- Métodos: Transferencia CUP, saldo móvil, USDT BNB Smart Chain (BEP20) y wallet interna Coronas.
- 1 Corona = 1 USD. Depósitos CUP: 1,250 CUP/USD. Coste actual de compra de USDT: 1,250 CUP.
- Precios automáticos: margen 13 %, redondeo hacia arriba a múltiplos de 10 CUP. Saldo móvil: 330 unidades = 1,146 CUP.
- Mantener la wallet activa. Compras con Coronas automáticas; depósitos externos requieren aprobación administrativa; devoluciones de pagos con Coronas vuelven a Coronas.
- No cambiar márgenes, tasas, paquetes, cantidades, promociones, regiones o métodos de pago sin autorización.
- Nunca mostrar el nombre ni datos internos del proveedor al cliente.

## Proveedor y catálogo
El dueño quiere sustituir Central One por fallos reportados de validación/entrega y pérdida de confianza. No presentar acusaciones como hechos demostrados. Hay un formulario de contacto con Codashop/CodaShop enviado y una respuesta pendiente; aún no está verificado que sea canal directo con Garena ni que ofrezca B2B.
- Diseñar el nuevo proveedor tras un adaptador para no rehacer checkout, wallet y órdenes.
- Validar por escrito fuente/autorización, API, juegos/regiones, validación de ID, estados, reembolsos, saldo mínimo y comisiones.
- Límite inicial de riesgo del dueño: 10 USD. No aumentar sin autorización.
- Probar pedidos pequeños reales solo después de aislar staging y con permiso.
- Último catálogo inspeccionado: 548 registros vinculados al proveedor anterior. Activos y visibles: Free Fire 6, Blood Strike 22, Mobile Legends 11, PUBG Mobile 29, Arena Breakout 27.
- Mobile Legends publicado en GLOBAL; Blood Strike GLOBAL. Ocho productos Free Fire EVO (cajas/fragmentos) siguen inactivos y ocultos. Mantenerlos así hasta que se valide el nuevo proveedor.
- Una prueba previa de 110 diamantes Free Fire se entregó correctamente. Faltaba una cuenta de prueba de Blood Strike.

## UX y preferencias
- Español, mobile-first, bajo consumo de datos, compatible con Android modestos y redes lentas de Cuba.
- Azul claro y blanco como paleta; morado solo como acento limitado.
- Evitar scroll horizontal, zoom-out, galerías pesadas, vídeo autoplay y nuevas dependencias grandes.
- Usar assets/capturas reales del dueño o del repositorio; no inventar imágenes de productos ni reseñas.
- Sin compra como invitado. Antes de iniciar sesión no mostrar paquetes ni precios. Mantener IDs de jugador, nunca contraseñas del juego.
- Reseñas solo tras entrega confirmada: 1–5 estrellas y comentario del perfil registrado; no crear foro/chat público.
- Tarjetas de pedidos compactas, detalles expandibles y soporte fácil de encontrar.

## Flujo de trabajo obligatorio
1. Verificar `git status`, rama, remoto y commit antes de editar.
2. Inspeccionar archivos y código relacionados; delimitar el cambio mínimo.
3. Trabajar en rama de tarea desde la rama de desarrollo.
4. Hacer pruebas locales sin escritura a servicios reales.
5. Revisar el diff completo y buscar secretos.
6. Crear commit y PR con descripción y pruebas honestas.
7. Esperar la revisión/autorización del dueño; no fusionar ni desplegar por cuenta propia.

## Primera tarea recomendada
Hacer una auditoría SOLO DE LECTURA de la rama de desarrollo: confirmar remoto/rama, revisar estructura, dependencias, migraciones, Edge Functions, archivos rastreados que pudieran contener secretos y comprobar la URL de Supabase. Reportar claramente que la rama aún apunta a producción y proponer cómo pasar a staging. No modificar archivos, no abrir sesión en la tienda local, no llamar APIs de producción y no ejecutar operaciones que escriban datos.