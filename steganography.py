from PIL import Image
import os

def hide_text(image_path, text, output_path):
    """
    Oculta un string de texto en una imagen PNG usando esteganografía LSB.
    """
    # Abrir la imagen
    image = Image.open(image_path)
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Obtener los píxeles
    pixels = list(image.getdata())
    
    # Convertir el texto a binario, agregando un delimitador (byte nulo)
    bin_text = ''.join(format(ord(c), '08b') for c in text) + '00000000'
    
    # Verificar si hay suficientes píxeles
    if len(bin_text) > len(pixels) * 3:
        raise ValueError("El texto es demasiado largo para la imagen.")
    
    # Modificar los LSB de los píxeles
    new_pixels = []
    bit_index = 0
    for pixel in pixels:
        r, g, b = pixel
        if bit_index < len(bin_text):
            r = (r & ~1) | int(bin_text[bit_index])
            bit_index += 1
        if bit_index < len(bin_text):
            g = (g & ~1) | int(bin_text[bit_index])
            bit_index += 1
        if bit_index < len(bin_text):
            b = (b & ~1) | int(bin_text[bit_index])
            bit_index += 1
        new_pixels.append((r, g, b))
    
    # Crear nueva imagen
    new_image = Image.new('RGB', image.size)
    new_image.putdata(new_pixels)
    new_image.save(output_path, 'PNG')
    print(f"Texto oculto en {output_path}")

def extract_text(image_path):
    """
    Extrae el string de texto oculto en una imagen PNG usando esteganografía LSB.
    """
    # Abrir la imagen
    image = Image.open(image_path)
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Obtener los píxeles
    pixels = list(image.getdata())
    
    # Extraer los LSB
    bin_text = ''
    for pixel in pixels:
        r, g, b = pixel
        bin_text += str(r & 1)
        bin_text += str(g & 1)
        bin_text += str(b & 1)
    
    # Convertir de binario a texto hasta el delimitador
    text = ''
    for i in range(0, len(bin_text), 8):
        byte = bin_text[i:i+8]
        if byte == '00000000':
            break
        text += chr(int(byte, 2))
    
    return text

if __name__ == "__main__":
    # Ejemplo de uso
    # Crear una imagen de prueba si no existe
    if not os.path.exists('test_image.png'):
        img = Image.new('RGB', (100, 100), color='white')
        img.save('test_image.png')
    
    # Ocultar texto
    hide_text('test_image.png', 'Metadatos de configuración', 'output.png')
    
    # Extraer texto
    extracted = extract_text('output.png')
    print(f"Texto extraído: {extracted}")