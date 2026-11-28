# Buscador de Ofertas — Ktronix

Script en Python que consulta la página de un producto en **Ktronix** (como un nevecón Mabe Side by Side), extrae su precio actual con `BeautifulSoup` (`span#js-original_price`) y limpia el texto del precio.

## Tecnologías usadas
- `requests` para consultar la página del producto.
- `BeautifulSoup` (`bs4`) para localizar y extraer la etiqueta del precio.

## Uso rápido
1. Instala las dependencias: `pip install requests beautifulsoup4`
2. Ejecuta `python main.py` para consultar el precio del producto.
