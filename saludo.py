def saludar(nombre_completo):
    
    # Validación: si el nombre está vacío o es None
    if not nombre_completo:
        return "Hola, amigo"
    
    return f"Hola {nombre_completo}"


if __name__ == "__main__":
    print(saludar("Roberta Mallcu"))  
    print(saludar(""))  
