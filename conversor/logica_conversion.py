def binario_a_decimal(binario):
    """Convierte un número binario a decimal"""
    try:
        return int(binario, 2)
    except ValueError:
        return None

def binario_a_octal(binario):
    """Convierte un número binario a octal"""
    try:
        decimal = int(binario, 2)
        return oct(decimal)[2:]  # [2:] para quitar el prefijo '0o'
    except ValueError:
        return None

def binario_a_hexadecimal(binario):
    """Convierte un número binario a hexadecimal"""
    try:
        decimal = int(binario, 2)
        return hex(decimal)[2:].upper()  # [2:] para quitar el prefijo '0x'
    except ValueError:
        return None

def realizar_conversiones(binario):
    """Realiza todas las conversiones y retorna un diccionario con los resultados"""
    return {
        'decimal': binario_a_decimal(binario),
        'octal': binario_a_octal(binario),
        'hexadecimal': binario_a_hexadecimal(binario)
    }