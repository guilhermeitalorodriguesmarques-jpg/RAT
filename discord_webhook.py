import requests

def send_image_to_discord(webhook_url, image_path, message=""):
    """
    Envía una imagen a un canal de Discord usando un webhook.
    """
    try:
        with open(image_path, 'rb') as f:
            files = {'file': f}
            data = {'content': message}
            response = requests.post(webhook_url, files=files, data=data)
            if response.status_code == 204:
                print("Imagen enviada exitosamente a Discord.")
            else:
                print(f"Error al enviar la imagen: {response.status_code} - {response.text}")
    except FileNotFoundError:
        print(f"Archivo no encontrado: {image_path}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Ejemplo de uso
    # Reemplaza con tu URL de webhook real
    WEBHOOK_URL = "https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_WEBHOOK_TOKEN"
    IMAGE_PATH = "output.png"  # Ruta a la imagen local
    MESSAGE = "Aquí está la imagen con metadatos ocultos."
    
    send_image_to_discord(WEBHOOK_URL, IMAGE_PATH, MESSAGE)