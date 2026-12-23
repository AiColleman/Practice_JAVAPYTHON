import pyautogui
import time
import webbrowser

contact = "51979791085"
message = "oe imbesil"

# Abrir WhatsApp Web directamente en el chat del contacto
webbrowser.open(f"https://web.whatsapp.com/send?phone={contact}")
time.sleep(15)  # Esperar a que cargue la página y el chat

# Escribir y enviar el mensaje 100 veces
for _ in range(100):
    pyautogui.write(message)
    pyautogui.press('enter')  # Enviar
    time.sleep(0.5)  # Pequeña pausa de medio segundo para no saturar WhatsApp
    
    
## pywhatkit es una biblioteca de Python que permite enviar mensajes de WhatsApp de manera automatizada. Para usarla, primero debes instalarla usando pip:

# pyautogui es una biblioteca de Python que permite controlar el mouse y el teclado para automatizar tareas en la computadora. En este caso, se utiliza para escribir y enviar mensajes en WhatsApp Web. Para usarla, primero debes instalarla usando pip:
# pip install pyautogui
