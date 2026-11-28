import requests
import smtplib
from email.message import EmailMessage
from bs4 import BeautifulSoup
import os
from dotenv import load_dotenv


load_dotenv()

MI_EMAIL = os.environ.get("MI_EMAIL")
EMAIL = os.environ.get("EMAIL")
PASSWORD = os.environ.get("PASSWORD")
PRECIO_OBJETIVO = 3000000

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "es-CO,es;q=0.9,en;q=0.8",
}



url = "https://www.ktronix.com/nevecon-mabe-side-by-side-529-litros-msl565qmlsp0-black/p/757638431323"
respuesta = requests.get(url, headers=headers)

respuesta.encoding = "utf-8"
web_page =respuesta.text

soup = BeautifulSoup(respuesta.content, "html.parser")
#print(web_page)

t = soup.find("h1", class_="js-main-title")
titulo = t.getText()
p = soup.find("span", id="js-original_price")
price = p.getText().split()[0]
precio= float(price[1:].replace(".", ""))
#print(price)
print(titulo)
print(precio)

mensaje = (
            f"¡Se encontró una oferta imperdible!\n\n"
            f"Nevecon: {titulo}\n"
            f"Precio: ${precio} COP\n"
            f"Link: https://www.ktronix.com/nevecon-mabe-side-by-side-529-litros-msl565qmlsp0-black/p/757638431323 "

        )

if precio < PRECIO_OBJETIVO:
    with smtplib.SMTP('smtp.gmail.com', 587) as conexion:
        conexion.starttls()
        conexion.login(user=MI_EMAIL, password=PASSWORD)

        msg = EmailMessage()
        msg.set_content(mensaje)
        msg['Subject'] = (f"🚨 ¡Alerta de descuento ! "
                              f"{titulo}")
        msg['From'] = MI_EMAIL
        msg['To'] = EMAIL

        # Conexión y envío seguro
        conexion.send_message(msg)
        print("¡Correo de notificación enviado con éxito!")
