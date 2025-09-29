# ========================================
# Proyecto: ArmaTuLogin+San Martin
# Script de pre-entrega #1 (login simple)
# ========================================

usuarios = {}

def registrar_usuario():
    print("\n=== Registro de Usuario ===")
    usuario = input("Ingrese un nombre de usuario: ")
    if usuario in usuarios:
        print("⚠️ El usuario ya existe. Intente con otro.")
        return
    contraseña = input("Ingrese una contraseña: ")
    usuarios[usuario] = contraseña
    print(f"✅ Usuario '{usuario}' registrado correctamente.")

def login_usuario():
    print("\n=== Login de Usuario ===")
    usuario = input("Ingrese su nombre de usuario: ")
    contraseña = input("Ingrese su contraseña: ")
    if usuario in usuarios and usuarios[usuario] == contraseña:
        print(f"✅ Bienvenido, {usuario}!")
    else:
        print("❌ Usuario o contraseña incorrectos.")

def mostrar_usuarios():
    print("\n=== Lista de usuarios registrados ===")
    if not usuarios:
        print("⚠️ No hay usuarios registrados todavía.")
    else:
        for i, (usuario, contraseña) in enumerate(usuarios.items(), start=1):
            print(f"{i}. Usuario: {usuario} | Contraseña: {contraseña}")

def menu():
    while True:
        print("\n========= MENÚ PRINCIPAL =========")
        print("1. Registrar usuario")
        print("2. Login de usuario")
        print("3. Mostrar usuarios")
        print("4. Salir")
        opcion = input("Seleccione una opción (1-4): ")
        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            login_usuario()
        elif opcion == "3":
            mostrar_usuarios()
        elif opcion == "4":
            print("👋 ¡Gracias por usar ArmaTuLogin+San Martin!")
            break
        else:
            print("⚠️ Opción no válida. Intente de nuevo.")

if __name__ == '__main__':
    menu()
