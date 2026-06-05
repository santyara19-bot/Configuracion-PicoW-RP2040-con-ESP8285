from machine import UART, Pin 
import time 
 
uart = UART(0, 115200, tx=Pin(0), rx=Pin(1)) 
 
def enviar(cmd, espera=2): 
    while uart.any(): 
        uart.read() 
 
    print(">>", cmd) 
    uart.write((cmd + "\r\n").encode()) 
 
    time.sleep(espera) 
 
    while uart.any(): 
        print(uart.read().decode(), end="") 
 
enviar('AT+CIPSTART="TCP","example.com",80', 3) 
 
peticion = ( 
    "GET / HTTP/1.1\r\n" 
    "Host: example.com\r\n" 
    "Connection: close\r\n\r\n" 
) 
 
enviar(f"AT+CIPSEND={len(peticion)}", 2) 
 
uart.write(peticion.encode()) 
 
time.sleep(5) 
 
while uart.any(): 
    print(uart.read().decode(), end="") 