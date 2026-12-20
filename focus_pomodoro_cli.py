import time
import random
import sys

FRASES_ENFOQUE = [
    "Deep work is the superpower of the 21st century.",
    "Small consistent steps build extraordinary outcomes.",
    "Stay focused. Ship great work. Nothing unnecessary.",
    "Your future self is watching what you build today.",
    "Discipline beats motivation every single day."
]

def barra_progreso(segundos_totales, etiqueta):
    for restante in range(segundos_totales, -1, -1):
        mins, segs = divmod(restante, 60)
        completado = segundos_totales - restante
        porcentaje = int((completado / segundos_totales) * 20) if segundos_totales > 0 else 20
        barra = "█" * porcentaje + "░" * (20 - porcentaje)
        sys.stdout.write(f"\r{etiqueta} [{barra}] {mins:02d}:{segs:02d} ")
        sys.stdout.flush()
        if restante > 0:
            time.sleep(1)
    print("\n")

def main():
    print("=" * 48)
    print("   AETHEL STUDIO // MINIMALIST FOCUS TIMER")
    print("=" * 48)
    print(f"💡 \"{random.choice(FRASES_ENFOQUE)}\"\n")

    try:
        estudio_min = int(input("⏱️  Minutos de estudio concentrado (ej. 25): ").strip() or "25")
        descanso_min = int(input("☕ Minutos de descanso (ej. 5): ").strip() or "5")
        ciclos = int(input("🔁 Número de sesiones (ej. 2): ").strip() or "2")

        for sesion in range(1, ciclos + 1):
            print(f"\n🚀 Sesión {sesion}/{ciclos} — ¡Modo enfoque activado!")
            barra_progreso(estudio_min * 60, "Enfoque ")
            print("\a🔔 ¡Tiempo de estudio completado!")

            if sesion < ciclos:
                print(f"🌿 Descanso corto de {descanso_min} minutos...")
                barra_progreso(descanso_min * 60, "Descanso")
                print("\a✨ ¡Descanso terminado! Volvemos al trabajo.")

        print("\n🏆 ¡Todas las sesiones completadas! Gran trabajo hoy.")
    except ValueError:
        print("⚠️ Por favor, introduce solo números enteros.")
    except KeyboardInterrupt:
        print("\n\n⏸️ Temporizador detenido. ¡Nos vemos en la próxima sesión!")

if __name__ == "__main__":
    main()
