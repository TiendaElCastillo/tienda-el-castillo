-- Recupera los pases semanales y mensuales de Free Fire solo cuando el proveedor
-- confirma que siguen activos, disponibles y admiten la validación de ID.
-- El pase semanal básico se mantiene oculto y no puede iniciar nuevos pedidos.
-- Aplicar únicamente en el proyecto Supabase de staging después de completar
-- su esquema y verificar el aislamiento de producción.

UPDATE public.products
SET storefront_visible = false
WHERE game = 'Free Fire'
  AND translate(lower(coalesce(name, '')), 'áéíóúü', 'aeiouu') ~ '(semanal|weekly)'
  AND translate(lower(coalesce(name, '')), 'áéíóúü', 'aeiouu') ~ '(basico|basic)';

UPDATE public.products
SET active = true,
    storefront_visible = true
WHERE game = 'Free Fire'
  AND provider_region = 'LATAM'
  AND provider_product_id IS NOT NULL
  AND provider_currency = 'USD'
  AND provider_status = 'active'
  AND provider_in_stock IS TRUE
  AND provider_validation_supported IS TRUE
  AND provider_requires_target IS TRUE
  AND price_transfer > 0
  AND price_mobile > 0
  AND price_usdt > 0
  AND coalesce(provider_sku, '') NOT ILIKE 'NIVEL-%'
  AND translate(lower(coalesce(name, '')), 'áéíóúü', 'aeiouu') !~ '(subida de nivel|mejora de nivel|level up)'
  AND (
    (
      translate(lower(coalesce(name, '')), 'áéíóúü', 'aeiouu') ~ '(semanal|weekly)'
      AND translate(lower(coalesce(name, '')), 'áéíóúü', 'aeiouu') !~ '(basico|basic)'
    )
    OR translate(lower(coalesce(name, '')), 'áéíóúü', 'aeiouu') ~ '(mensual|monthly)'
  );

-- "Pase Booyah" se presenta con ese nombre en la interfaz de cliente.
-- Se conserva el nombre original del proveedor en la base de datos para no
-- romper la sincronización del catálogo ni la trazabilidad del SKU.
