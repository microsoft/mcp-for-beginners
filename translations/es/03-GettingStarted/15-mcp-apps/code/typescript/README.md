# Ejecuta el ejemplo de MCP App

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un servidor MCP local que proporciona interfaces de aplicaciones interactivas a un
host compatible.

## Lo que aprenderás

Inicia el servidor, conecta un host e inspecciona el resultado de una herramienta y su interfaz.

## Requisitos previos

Completa la [lección de MCP Apps](../../README.md), usa Node.js 26.14.0 LTS y
parte de un clon completo del repositorio. Necesitarás VS Code con Copilot o el
host básico incluido y un navegador.

## Instalación

1. Ve a la carpeta *my-app*
1. Ejecuta `npm ci` para instalar las dependencias bloqueadas del frontend y el backend.

Compila las declaraciones del backend y la interfaz de usuario del frontend antes de iniciar el servidor:

```sh
npm run build
```

La compilación verifica los tipos del backend y escribe el paquete de la interfaz de usuario en `dist/mcp-app.html`.
El resultado generado no está confirmado en el repositorio. Ejecuta `npm test` para reconstruir y probar el
servidor sin un host compatible con interfaces de usuario.

## Ejecutar el backend

`npm start` ejecuta dos procesos: Vite vuelve a compilar la interfaz de usuario de la aplicación (`mcp-app.html`)
cuando hay cambios, y `tsx` ejecuta el servidor (`main.ts`). El script también funciona en
Windows.

Esta aplicación tiene dos partes: una parte de backend y una parte de host.

Inicia el backend con:

```sh
npm start
```

Esto inicia el backend en `http://127.0.0.1:3001/mcp`. Expone `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click` y la herramienta de aplicación
llamada `ping` (no el método ping del protocolo eliminado). Todas, excepto `ping`,
enlazan a un recurso de interfaz de usuario (`ui://...`) que representa un host.

El ejemplo solo está disponible en la interfaz de loopback y permite los orígenes de navegador `http://127.0.0.1:8080`
y `http://localhost:8080`. No hagas público un puerto reenviado. Una implementación remota
requiere ajustes explícitos de Host/Origin de confianza, HTTPS y
autenticación; la implementación no forma parte de este ejercicio local.

## Opción 1: Prueba la aplicación en Visual Studio Code

Con el backend en ejecución, selecciona **Copilot** como destino de sesión de VS Code.
Ejecuta **MCP: Add Server**, elige **HTTP** e introduce
`http://127.0.0.1:3001/mcp`. Asigna un nombre al servidor, elige **Global** >
**Copilot Global** y revisa cualquier solicitud de confianza.

Pídele a Copilot que use la herramienta `get-faq` del servidor e inspecciona el resultado de la herramienta.
Un host compatible con MCP Apps puede representar la interfaz asociada, como en este
ejemplo anterior de VS Code:

![Interfaz de preguntas frecuentes que muestra una respuesta sobre la garantía y un campo de consulta.](../../../../../../translated_images/es/vscode-ui.f2771dcfce25ca0f.webp)

## Opción 2: Prueba la aplicación con un host

Esta lección incluye una copia del host básico de
<https://github.com/modelcontextprotocol/ext-apps> en
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Se instala y compila por separado, así que no necesitas clonar el repositorio
de origen. Ese repositorio contiene más hosts por si quieres probar otros.

Deja en ejecución el backend del paso anterior y, luego, abre un terminal aparte:

1. Ve a *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Instala las dependencias:

    ```sh
    npm ci
    ```

1. Compila e inicia el host:

    ```sh
    npm start
    ```

    Esto sirve el host en `http://localhost:8080` (y su entorno aislado en el puerto
    8081). Ábrelo en el navegador; se conecta al backend en
    `http://127.0.0.1:3001/mcp`. El host muestra un selector de servidor y herramienta:

    ![Host básico con get-time seleccionado y un botón Llamar a la herramienta.](../../../../../../translated_images/es/mcp-app.50dd20a779bea32f.webp)

El host incluido fija `2026-07-28` y no vuelve a intentarlo con un transporte SSE
heredado. Usa Node.js 26.14.0 LTS y un host de MCP Apps que admita esta
revisión del protocolo.

## Prueba la aplicación

Prueba la aplicación de la siguiente manera:

- Selecciona el botón **Call Tool** con `get-time` seleccionado. La marca de tiempo
  devuelta varía:

    ![Resultado de la herramienta que muestra una marca de tiempo y un indicador de carga para la interfaz.](../../../../../../translated_images/es/tool-result.cfec4814ce8e0146.webp)

Revisa el resultado de la herramienta y la interfaz representada antes de continuar.

## Solución de problemas

Si el host no puede conectarse, comprueba que el backend siga en ejecución en
`http://127.0.0.1:3001/mcp`. Si la interfaz no aparece, confirma que
tu host admita MCP Apps e inspecciona el resultado de la herramienta.

## Comprueba lo que has aprendido

¿El ejemplo de aplicación local proporciona autenticación de producción? No. Se vincula a
loopback y necesita controles adicionales antes de una implementación remota.

## Resumen

Un host de MCP Apps puede representar el recurso de interfaz de usuario asociado a una herramienta.

## Qué sigue

Revisa el [host básico](../../ext-apps/examples/basic-host/README.md) para aprender
cómo representa las interfaces de aplicaciones.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->