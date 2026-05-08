import os
from steganography import hide_text
from discord_webhook import send_image_to_discord

def main():
    # Pedir comando por consola
    command = input("Ingresa el comando a ocultar: ")
    
    # Imagen limpia (crear una si no existe)
    clean_image = 'clean.png'
    if not os.path.exists(clean_image):
        from PIL import Image
        img = Image.new('RGB', (100, 100), color='white')
        img.save(clean_image)
    
    # Ocultar el comando
    output_image = 'hidden.png'
    hide_text(clean_image, command, output_image)
    
    # Subir a Discord
    webhook_url = input("Ingresa la URL del webhook de Discord: ")
    message = "Comando oculto enviado."
    send_image_to_discord(webhook_url, output_image, message)
    
    print("Comando enviado exitosamente.")

if __name__ == "__main__":
    main()