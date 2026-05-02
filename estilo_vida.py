import json
from datetime import datetime

# Archivo donde guardaremos los datos
ARCHIVO_DATOS = "estilo_vida.json"

def cargar_datos():
    """Carga los datos guardados previamente"""
    try:
        with open(ARCHIVO_DATOS, 'r') as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []

def guardar_datos(datos):
    """Guarda los datos en un archivo JSON"""
    with open(ARCHIVO_DATOS, 'w') as archivo:
        json.dump(datos, archivo, indent=4)

def hacer_preguntas_diarias():
    """Hace preguntas básicas del día a día"""
    print("\n" + "="*50)
    print("🌟 CUESTIONARIO DE ESTILO DE VIDA 🌟")
    print("="*50 + "\n")
    
    respuestas = {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "preguntas": {}
    }
    
    # Pregunta 1: Sueño
    print("1️⃣  ¿Cuántas horas dormiste anoche?")
    respuestas["preguntas"]["horas_sueno"] = input("   Respuesta: ")
    
    # Pregunta 2: Ejercicio
    print("\n2️⃣  ¿Hiciste ejercicio hoy? (sí/no)")
    respuestas["preguntas"]["ejercicio"] = input("   Respuesta: ")
    
    # Pregunta 3: Comida saludable
    print("\n3️⃣  ¿Comiste saludable hoy? (sí/no)")
    respuestas["preguntas"]["comida_saludable"] = input("   Respuesta: ")
    
    # Pregunta 4: Agua
    print("\n4️⃣  ¿Tomaste suficiente agua? (sí/no)")
    respuestas["preguntas"]["agua"] = input("   Respuesta: ")
    
    # Pregunta 5: Productividad
    print("\n5️⃣  ¿Fuiste productivo hoy? (poco/medio/mucho)")
    respuestas["preguntas"]["productividad"] = input("   Respuesta: ")
    
    # Pregunta 6: Estrés
    print("\n6️⃣  ¿Cómo fue tu nivel de estrés? (bajo/medio/alto)")
    respuestas["preguntas"]["estres"] = input("   Respuesta: ")
    
    # Pregunta 7: Ánimo
    print("\n7️⃣  ¿Cómo estuvo tu ánimo? (malo/regular/bueno/excelente)")
    respuestas["preguntas"]["animo"] = input("   Respuesta: ")
    
    # Pregunta 8: Nota personal
    print("\n8️⃣  ¿Algo importante que pasó hoy? (opcional)")
    respuestas["preguntas"]["nota_personal"] = input("   Respuesta: ")
    
    return respuestas

def mostrar_menu():
    """Muestra el menú principal"""
    print("\n" + "="*50)
    print("📋 MENÚ PRINCIPAL")
    print("="*50)
    print("1. Responder cuestionario de hoy")
    print("2. Ver respuestas guardadas")
    print("3. Ver resumen de esta semana")
    print("4. Salir")
    print("="*50)
    return input("\n¿Qué quieres hacer? (1-4): ")

def ver_respuestas():
    """Muestra todas las respuestas guardadas"""
    datos = cargar_datos()
    
    if not datos:
        print("\n⚠️  No hay datos guardados aún.")
        return
    
    print("\n" + "="*50)
    print("📊 RESPUESTAS GUARDADAS")
    print("="*50)
    
    for i, entrada in enumerate(datos, 1):
        print(f"\n📅 Entrada {i} - {entrada['fecha']}")
        print("-" * 50)
        for pregunta, respuesta in entrada['preguntas'].items():
            pregunta_limpia = pregunta.replace("_", " ").capitalize()
            print(f"  • {pregunta_limpia}: {respuesta}")

def ver_resumen():
    """Muestra un resumen de esta semana"""
    datos = cargar_datos()
    
    if not datos:
        print("\n⚠️  No hay datos guardados aún.")
        return
    
    print("\n" + "="*50)
    print("📈 RESUMEN SEMANAL")
    print("="*50)
    
    total_entradas = len(datos)
    print(f"\n✅ Total de días registrados: {total_entradas}")
    
    # Contar ejercicios
    ejercicios = sum(1 for d in datos if d['preguntas'].get('ejercicio', '').lower() == 'sí')
    print(f"💪 Días con ejercicio: {ejercicios}/{total_entradas}")
    
    # Contar comida saludable
    comidas = sum(1 for d in datos if d['preguntas'].get('comida_saludable', '').lower() == 'sí')
    print(f"🥗 Días con comida saludable: {comidas}/{total_entradas}")
    
    # Contar agua
    agua = sum(1 for d in datos if d['preguntas'].get('agua', '').lower() == 'sí')
    print(f"💧 Días tomando suficiente agua: {agua}/{total_entradas}")
    
    print("\n" + "="*50)

def main():
    """Función principal"""
    while True:
        opcion = mostrar_menu()
        
        if opcion == "1":
            respuestas = hacer_preguntas_diarias()
            datos = cargar_datos()
            datos.append(respuestas)
            guardar_datos(datos)
            print("\n✅ ¡Respuestas guardadas correctamente!")
            
        elif opcion == "2":
            ver_respuestas()
            
        elif opcion == "3":
            ver_resumen()
            
        elif opcion == "4":
            print("\n👋 ¡Hasta luego! Sigue cuidando tu estilo de vida. 🌟")
            break
            
        else:
            print("\n❌ Opción no válida. Intenta de nuevo.")

# Ejecutar el programa
if __name__ == "__main__":
    main()
