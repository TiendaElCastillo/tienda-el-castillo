# Correos de recuperación de Tienda El Castillo

## Plantilla preparada
Archivo: `reset-password.html`

Asunto recomendado:
`Recupera el acceso a tu cuenta | Tienda El Castillo 🏰`

Panel:
Supabase Dashboard → Authentication → Emails → Templates → Reset Password.

Pega el contenido HTML de `reset-password.html` en la plantilla **Reset Password** y guarda.

## Nombre y dirección del remitente
La plantilla cambia el contenido del mensaje, pero no cambia el remitente visible. Eso se configura por separado en:
Supabase Dashboard → Authentication → SMTP Settings.

Valores de marca:
- Sender name: `Tienda El Castillo 🏰`
- From email: `tiendaelcastillo.recargas@gmail.com`.

No guardar contraseñas SMTP, app passwords ni claves API en este repositorio.

## Proveedor de correo

Se seleccionó Gmail de la tienda como remitente: `tiendaelcastillo.recargas@gmail.com`.

Configuración SMTP prevista para Gmail:
- Host: `smtp.gmail.com`
- Puerto: `587`
- Seguridad: STARTTLS/TLS
- Usuario SMTP: `tiendaelcastillo.recargas@gmail.com`
- Contraseña SMTP: contraseña de aplicación de Google (no la contraseña normal de Gmail).

Supabase Auth necesita un SMTP personalizado para enviar a clientes externos de manera fiable y permitir plantillas de marca en los proyectos Free recientes. La configuración afecta a todo el proyecto Auth (confirmaciones, recuperación y otros correos), no solo al restablecimiento de contraseña.

Antes de cambiar SMTP en producción:
1. elegir y verificar la dirección remitente;
2. configurar SMTP y el nombre de remitente;
3. guardar la plantilla Reset Password;
4. comprobar el flujo con una cuenta de prueba;
5. confirmar que el enlace vuelve a la web y permite cambiar la contraseña.

**No aplicar la configuración SMTP mientras la rama de desarrollo siga conectada al proyecto Supabase de producción.** La rama `work/store-development-20261120` contiene código separado, pero su URL Supabase apunta al proyecto activo de producción. El proyecto `Tienda-El-Castillo-Pruebas` aparece pausado/inactivo y requiere preparación separada antes de probar Auth allí.
