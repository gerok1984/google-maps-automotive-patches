# Google Maps Automotive para BYD

Google Maps Automotive ya parcheado para instalar directamente en la pantalla del coche. Probado con éxito en un **BYD Dolphin (DiLink 3, Android 10)** con microG-RE 7.3.0.

No necesitas parchear el APK ni utilizar un ordenador para prepararlo. Solo tienes que disponer de un método para instalar APK en tu BYD.

![Google Maps Automotive en un BYD Dolphin](docs/byd-24017.webp)

## Descargas e instalación

### 1. Instalar microG-RE

**[⬇ Descargar microG-RE 7.3.0 (ARM64)](https://github.com/gerok1984/google-maps-automotive-patches/releases/download/v0.2.5-byd/microg-7.3.0-icon-arm64-v8a.apk)**

1. Si ya tienes otra versión de microG distinta instalada, el autor original recomienda desinstalarla primero. Ten en cuenta que podrías perder su configuración o afectar a otras aplicaciones que la utilicen.
2. Instala el APK de microG-RE en el coche.
3. En los ajustes de BYD, busca **Disable Autostart** (Desactivar inicio automático) y deja desactivada la opción correspondiente a **MicroG RE**, para permitir su inicio automático.
4. Abre microG-RE e inicia sesión con tu cuenta de Google.
5. Para enviar destinos desde el móvil al coche, activa **Cloud messaging** (mensajería en la nube) y deja activado **Device registration** (registro del dispositivo).

### 2. Instalar Google Maps Automotive

**[⬇ Descargar Google Maps Automotive 26.10.120003.E — parches 0.2.5](https://github.com/gerok1984/google-maps-automotive-patches/releases/download/v0.2.5-byd/Google-Maps-Automotive-26.10.120003.E-patches-0.2.5.apk)**

1. Instala el APK y abre la aplicación **Maps**.
2. Concede los permisos necesarios para la navegación.
3. Si aparece el mensaje **MicroG-RE needs a setting**, pulsa **Do it now**, marca **Always allow** (Permitir siempre) y confirma. Es importante para que microG siga proporcionando la ubicación en DiLink 3.
4. Si quieres recibir rutas desde el móvil, permite también el inicio automático de **Maps** en **Disable Autostart**. Compruébalo de nuevo tras actualizar la app.

Si necesitas voces de navegación adicionales, consulta [Google TTS para microG-RE](https://github.com/fangkampanat/google-tts-microg) (opcional).

## Funciones principales

- Navegación con batería real del BYD y estimación de batería al llegar.
- Planificación de paradas de recarga y estimación de tiempos de carga.
- Velocidad y porcentaje de batería en pantalla.
- Envío de destinos desde Google Maps del móvil con la misma cuenta.
- Ventana flotante durante la navegación, modo día/noche y adaptación a pantalla dividida.
- Posicionamiento mejorado, incluso en túneles, en vehículos con los sensores compatibles.

La sincronización de batería y del modelo energético con la cuenta de Google puede desactivarse desde los ajustes de batería de Maps.

**Compatibilidad:** los APK están probados en un Dolphin con DiLink 3 (Android 10, ARM64). No se garantiza el funcionamiento en otros BYD o versiones de Android. La integración de batería no es compatible con híbridos enchufables. La traducción de esta guía no modifica el idioma de la aplicación.

## Créditos

Fork de [fangkampanat/google-maps-automotive-patches](https://github.com/fangkampanat/google-maps-automotive-patches), basado en sus [parches v0.2.5](https://github.com/fangkampanat/google-maps-automotive-patches/releases/tag/v0.2.5) y [microG-RE 7.3.0](https://github.com/MorpheApp/MicroG-RE/releases/tag/7.3.0).

Se conserva el código original de los parches, la licencia [GPL-3.0](LICENSE) y el aviso de atribución [NOTICE](NOTICE). Los APK son los archivos probados, sin modificaciones adicionales en este fork. Proyecto no oficial, sin afiliación con Google o BYD. La licencia del código de los parches no se extiende al software propietario de Google.

[Ver todas las descargas](https://github.com/gerok1984/google-maps-automotive-patches/releases)
