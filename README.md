# Configuración Pico W RP2040 con ESP8285

Guía paso a paso para habilitar la conectividad WiFi en placas RP2040 con ESP8285 integrado utilizando MicroPython, ESP_ATMod y comunicación UART.

## Descripción

Muchas placas RP2040 con ESP8285 integrado no incluyen un firmware funcional que permita utilizar el módulo WiFi desde MicroPython. Esta guía muestra el procedimiento completo para configurar correctamente ambos dispositivos, establecer la comunicación UART y habilitar la conectividad inalámbrica.
<p align="center">
  <img src="https://github.com/user-attachments/assets/f50474b1-be8d-445f-8bb2-fb42ab0e1f97" 
       alt="RP2040PicoW"
       width="341">
</p>
El proceso fue validado sobre una placa RP2040 Pico W con ESP8285 integrado utilizando MicroPython, PlatformIO, ESP_ATMod y comandos AT.

## Objetivos

- Configurar el RP2040 para trabajar con MicroPython.
- Instalar ESP_ATMod en el ESP8285.
- Establecer comunicación UART entre ambos dispositivos.
- Escanear redes WiFi disponibles.
- Conectarse a una red inalámbrica.
- Obtener dirección IP automáticamente.
- Verificar acceso a Internet mediante TCP.

## Contenido de la guía

1. Identificación de la placa.
2. Preparación del entorno de trabajo.
3. Conversión temporal del RP2040 en adaptador USB-Serie.
4. Instalación del firmware ESP_ATMod.
5. Compilación del firmware mediante PlatformIO.
6. Grabación del ESP8285.
7. Instalación de MicroPython.
8. Configuración de UART.
9. Pruebas con comandos AT.
10. Escaneo de redes WiFi.
11. Conexión a Internet.
12. Verificación de comunicación TCP.

## Resultado final

Al finalizar el procedimiento se obtiene:

- RP2040 funcionando con MicroPython.
- ESP8285 funcionando con ESP_ATMod.
- Comunicación UART operativa.
- Escaneo de redes WiFi.
- Conexión a red inalámbrica.
- Obtención automática de dirección IP.
- Acceso a Internet.
- Comunicación TCP.

## Posibles aplicaciones

- Envío de datos a plataformas IoT.
- Comunicación con servidores web.
- Integración con Node-RED.
- Comunicación MQTT.
- APIs REST.
- Automatización y monitoreo remoto.
- Sistemas de adquisición de datos.

## Software utilizado

- Thonny IDE
- Visual Studio Code
- PlatformIO
- Python
- esptool

## Hardware utilizado

- RP2040 con ESP8285 integrado
- Cable USB-C de datos
- Computador con Windows

## Créditos

Parte de la información presentada en esta guía corresponde a una adaptación práctica basada en el trabajo realizado por Jiri Bilek.

Repositorios originales:

- https://github.com/JiriBilek/RP2040_PicoW_ESP8285_Library
- https://github.com/JiriBilek/ESP_ATMod

Se reconoce y agradece el trabajo del autor, cuyos proyectos sirvieron como base para la elaboración y validación de esta guía.

## Licencia

Este repositorio se comparte con fines educativos, académicos y de aprendizaje.
