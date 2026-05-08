import subprocess

def execute_command(command):
    """
    Ejecuta un comando del sistema de forma silenciosa, capturando salida y errores.
    Devuelve el resultado como string.
    """
    try:
        # Ejecutar el comando con shell=True para comandos complejos
        result = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT)
        return result.decode('utf-8')
    except subprocess.CalledProcessError as e:
        # Capturar errores también
        return e.output.decode('utf-8')

if __name__ == "__main__":
    # Ejemplo de uso
    cmd = "echo 'Hola Mundo'"
    output = execute_command(cmd)
    print(f"Salida: {output}")
    
    # Ejemplo con error
    cmd_error = "ls /nonexistent"
    output_error = execute_command(cmd_error)
    print(f"Salida con error: {output_error}")