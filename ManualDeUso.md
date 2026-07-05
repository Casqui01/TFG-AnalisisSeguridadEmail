# Manual de uso - Analizador de Seguridad Email

Este programa permite analizar la configuración de seguridad de un dominio de correo electrónico mediante los mecanismos SPF, DMARC, DKIM, MX y STARTTLS. También incluye una herramienta para gestionar los selectores DKIM usados en los análisis.

## 1. Requisitos

Antes de ejecutar la aplicación, asegúrate de tener lo siguiente:

- Python 3.8 o superior (se recomienda 3.10 o 3.11).
- Acceso a Internet para realizar consultas DNS a los registros del dominio.
- Un terminal o consola de comandos.

### Dependencias necesarias

La aplicación requiere estas librerías de Python:

- customtkinter
- dnspython
- colorama
- reportlab

Estas dependencias pueden instalarse directamente en tu entorno Python o dentro de un entorno virtual.

## 2. Preparación del entorno

1. Abre una terminal en la carpeta del proyecto.
2. Instala las dependencias necesarias:

```bash
pip install customtkinter dnspython colorama reportlab
```

3. Verifica que las dependencias se puedan importar correctamente.

## 3. Entorno virtual (opcional)

No es obligatorio crear un entorno virtual para ejecutar la aplicación, pero sí es recomendable si quieres mantener las dependencias aisladas del resto de tus proyectos.

1. Crea un entorno virtual localmente:

```bash
python -m venv .venv
```

2. Activa el entorno virtual:

En Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Windows CMD:

```bat
.venv\Scripts\activate.bat
```

3. Instala las dependencias dentro del entorno virtual:

```bash
pip install customtkinter dnspython colorama reportlab
```

## 4. Cómo ejecutar la aplicación

El proyecto se puede ejecutar de dos formas distintas desde la carpeta raíz:

### Opción A: Interfaz gráfica (GUI)

```bash
python main_gui.py
```

### Opción B: Versión por terminal

```bash
python main_terminal.py
```

## 5. Menú principal

### En la versión por GUI

Al abrir la aplicación se mostrará una ventana principal con tres botones:

1. Análisis completo
2. Gestión de selectores DKIM
3. Salir

#### Opción 1: Análisis completo

Al pulsar esta opción aparecerá una pantalla donde podrás:

- Introducir el dominio a analizar.
- Elegir el modo DKIM entre:
  - Exhaustivo
  - Selectivo
  - Desde .eml
- Iniciar el análisis con el botón correspondiente.

Durante la ejecución, la aplicación mostrará los resultados en tiempo real en la ventana de texto. Al finalizar, podrás exportar los resultados en PDF, CSV o en ambos formatos.

#### Opción 2: Gestión de selectores DKIM

Esta opción abre una pantalla para administrar los selectores DKIM. Desde ahí puedes:

- Añadir un nuevo selector.
- Eliminar un selector existente.
- Ver la lista actual de selectores registrados.

#### Opción 3: Salir

Cierra la ventana de la aplicación.

### En la versión por terminal

Al iniciar la aplicación aparecerá un menú con estas opciones:

1. Análisis completo (SPF, DMARC, DKIM, MX, STARTTLS)
2. Gestión de selectores DKIM
3. Salir

### Opción 1: Análisis completo

Esta opción realiza un análisis completo del dominio introducido. Se pedirán los siguientes datos:

- Dominio a analizar: por ejemplo, gmail.com, outlook.com, yahoo.com o cualquier otro dominio.
- Método de análisis DKIM:
  - 1. Exhaustivo: prueba todos los selectores predefinidos.
  - 2. Selectivo: permite elegir un conjunto de selectores personalizados.
  - 3. Desde .eml: busca archivos .eml en la carpeta Correos y extrae el selector del mensaje.

Una vez finalizado, la herramienta mostrará:

- Si se han encontrado registros SPF, DMARC, DKIM, MX y STARTTLS.
- Una puntuación final de 0 a 5.
- Una clasificación según la calidad de la configuración.

Después, se podrá elegir exportar los resultados en uno de estos formatos:

- PDF
- CSV
- Ambos
- No exportar

### Opción 2: Gestión de selectores DKIM

Esta opción permite administrar los selectores DKIM usados por la herramienta.

Las acciones disponibles son:

- Listar selectores actuales.
- Añadir un nuevo selector.
- Eliminar un selector existente.
- Volver al menú principal.

Los selectores se guardan en el archivo de configuración de la aplicación.

### Opción 3: Salir

Cierra la aplicación.

## 6. Salidas generadas

Los resultados del análisis se pueden guardar en las siguientes ubicaciones:

- Informes/Informe_<dominio>_<modo>.pdf: informe en formato PDF.
- Informes/historico_analisis.csv: historial en formato CSV de los análisis realizados.

## 7. Notas importantes

- Para que el análisis funcione correctamente, el dominio debe ser resoluble públicamente y debe permitir consultas DNS.
- La carpeta Correos contiene ejemplos de mensajes .eml que pueden usarse para probar la opción de análisis DKIM desde un archivo de correo.
- Si un dominio no publica alguno de los registros, la herramienta lo indicará en la salida.

## 8. Ejemplo de uso rápido

1. Elige cómo quieres usar la herramienta:
   - GUI: `python main_gui.py`
   - Terminal: `python main_terminal.py`

2. Si eliges la versión por terminal, selecciona la opción 1.
3. Introduce un dominio, por ejemplo:

```text
gmail.com
```

4. Elige el modo DKIM que prefieras.
5. Revisa los resultados y exporta el informe si lo deseas.

Si necesitas ayuda adicional o deseas ampliar la herramienta, puedes revisar el código fuente de los módulos incluidos en la carpeta Modulos.
