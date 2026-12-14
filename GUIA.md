# DiffMerge en castellano

**SourceGear** desarrolla [DiffMerge](https://github.com/sourcegear/diffmerge). Este proyecto comunitario traduce la versión abierta en desarrollo. [Descarga el código y la traducción](https://github.com/kaoskinkae/DiffMerge-es/archive/refs/heads/main.zip).

## Comparar dos archivos plist sin tocar los originales

Si ya tienes DiffMerge en Aplicaciones y Python 3.8 o posterior, puedes usar esta utilidad con la aplicación que tienes instalada. No necesitas compilar la traducción para comparar archivos.

1. Descomprime el ZIP y abre Terminal.
2. Escribe `python3` seguido de un espacio. Arrastra `comparar.py` a Terminal.
3. Añade un espacio y arrastra el primer archivo plist. Repite con el segundo y pulsa Intro.

Ejemplo desde la carpeta descargada:

```sh
python3 comparar.py "/ruta/original.plist" "/ruta/revision.plist"
```

Para elegir otra copia de la aplicación, añade `--app` y arrastra la aplicación a Terminal antes de pulsar Intro.

La utilidad genera dos copias XML temporales de solo lectura y las elimina al terminar el proceso de DiffMerge. Ordena las claves de diccionario para evitar diferencias de orden y conserva el orden de las listas. Es una comparación de contenido. Los comentarios, el formato y el orden original de las claves pueden perderse en las copias. Para comparar texto XML literal, abre ambos archivos directamente. No publiques números de serie, UUID ni configuraciones privadas.

## Probar la traducción

El paquete de GitHub contiene el catálogo y el código de integración. Sigue las [instrucciones de compilación](README.md#build-on-macos) en un Mac Intel. La aplicación resultante se encuentra en la carpeta de compilación. Conserva tu versión habitual. Si macOS bloquea la copia, no desactives las protecciones.

Prueba primero con archivos de ejemplo y revisa Archivo, Edición, los botones de comparar y los avisos de guardado. La versión 4.2.1 no carga esta traducción por sí sola.
