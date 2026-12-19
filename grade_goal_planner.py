import datetime

def calcular_media(notas):
    if not notas:
        return 0.0
    return sum(notas) / len(notas)

def nota_necesaria(media_actual, num_actuales, media_objetivo, num_restantes):
    total_asignaturas = num_actuales + num_restantes
    puntos_totales_necesarios = media_objetivo * total_asignaturas
    puntos_actuales = media_actual * num_actuales
    return (puntos_totales_necesarios - puntos_actuales) / num_restantes

def main():
    print("=" * 45)
    print("  AETHEL STUDIO // ACADEMIC GOAL PLANNER")
    print("=" * 45)
    
    notas = []
    while True:
        entrada = input("\nIntroduce una nota (0-10) o escribe 'fin' para calcular: ").strip().lower()
        if entrada == "fin":
            break
        try:
            valor = float(entrada.replace(",", "."))
            if 0 <= valor <= 10:
                notas.append(valor)
            else:
                print("⚠️ Por favor, introduce un número entre 0 y 10.")
        except ValueError:
            print("⚠️ Entrada no válida. Escribe un número o 'fin'.")

    if not notas:
        print("\nNo has introducido ninguna nota. ¡Hasta pronto!")
        return

    media_actual = calcular_media(notas)
    print(f"\n📊 Tus notas ({len(notas)}): {notas}")
    print(f"⭐ Nota media actual: {media_actual:.2f} / 10")

    try:
        objetivo = float(input("\n🎯 ¿Cuál es tu nota media objetivo? (ej. 9.5): ").replace(",", "."))
        restantes = int(input("📚 ¿Cuántos exámenes o asignaturas te quedan?: "))

        if restantes > 0:
            necesaria = nota_necesaria(media_actual, len(notas), objetivo, restantes)
            print("\n" + "-" * 45)
            if necesaria > 10:
                print(f"🚀 Necesitarías un {necesaria:.2f} de media (supera el 10, ¡apunta al máximo posible!).")
            elif necesaria <= 0:
                print(f"🎉 ¡Ya has superado tu objetivo! Incluso sacando un 0 mantendrías el {objetivo:.2f}.")
            else:
                print(f"💡 Necesitas sacar una media de {necesaria:.2f} en los próximos {restantes} exámenes.")
            print("-" * 45)

            guardar = input("\n¿Quieres guardar este resumen en 'academic_report.txt'? (s/n): ").strip().lower()
            if guardar == "s":
                fecha = datetime.date.today().strftime("%d/%m/%Y")
                with open("academic_report.txt", "a", encoding="utf-8") as f:
                    f.write(f"[{fecha}] Media actual: {media_actual:.2f} | Objetivo: {objetivo:.2f} | Nota necesaria: {necesaria:.2f}\n")
                print("✅ Guardado en 'academic_report.txt'.")
    except ValueError:
        print("⚠️ Datos no válidos para el cálculo de objetivo.")

if __name__ == "__main__":
    main()
