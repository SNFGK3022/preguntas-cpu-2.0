import flet as ft
from pathlib import Path
import os
import winsound
import time
import threading

def main(page: ft.Page):
    page.title = "Reto: Decisiones interactivas"
    page.window_width = 420
    page.window_height = 720
    
    estado = {"actual": "inicio"} 
    
    # usar un contenedor mutable para que las funciones anidadas puedan modificarlo
    puntos = {"value": 0}

    # temporizador en segundos (1 minuto = 60s)
    timer_seconds = {"value": 60}

    # rutas para los sonidos (carpeta assets junto al paquete)
    ruta_base = Path(__file__).parent.parent
    ruta_assets = ruta_base / "assets"
    ruta_sonido_correcto = str(ruta_assets / "correct.wav")
    ruta_sonido_incorrecto = str(ruta_assets / "incorrect.wav")

    def sonido_suma():
        """Reproduce sonido de 'correct' de forma asíncrona."""
        try:
            if os.path.exists(ruta_sonido_correcto):
                winsound.PlaySound(ruta_sonido_correcto, winsound.SND_FILENAME | winsound.SND_ASYNC)
            else:
                # fallback: beep agudo
                winsound.Beep(1000, 200)
        except Exception:
            pass

    def sonido_resta():
        """Reproduce sonido de 'incorrect' de forma asíncrona."""
        try:
            if os.path.exists(ruta_sonido_incorrecto):
                winsound.PlaySound(ruta_sonido_incorrecto, winsound.SND_FILENAME | winsound.SND_ASYNC)
            else:
                # fallback: beep grave
                winsound.Beep(500, 200)
        except Exception:
            pass

    # Efectos visuales: parpadeo de fondo
    def parpadeo_verde():
        def efecto():
            for _ in range(3):
                page.bgcolor = ft.Colors.GREEN_200
                page.update()
                time.sleep(0.18)
                page.bgcolor = None
                page.update()
                time.sleep(0.12)
        threading.Thread(target=efecto, daemon=True).start()

    def parpadeo_rojo():
        def efecto():
            for _ in range(3):
                page.bgcolor = ft.Colors.RED_200
                page.update()
                time.sleep(0.18)
                page.bgcolor = None
                page.update()
                time.sleep(0.12)
        threading.Thread(target=efecto, daemon=True).start()

    titulo = ft.Text("Cuestionario CPUs ", size=22, weight="bold")
    # texto del timer que se mostrará en la esquina (un poquito más grande)
    timer_text = ft.Text("01:00", size=30, weight="bold")
    texto = ft.Text("", size=18)
    # encabezado: título a la izquierda, timer a la derecha
    header = ft.Row([titulo, timer_text], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    # mostrador de puntaje en la interfaz
    puntaje_text = ft.Text(f"Puntos: {puntos['value']}", size=18)
    imagen = ft.Image(src="", width=280, height=180, fit=ft.ImageFit.CONTAIN, visible=False)
    
    btn_si  = ft.ElevatedButton("Verdadero")
    btn_no  = ft.ElevatedButton("Falso")
    btn_reset= ft.ElevatedButton("Reiniciar", icon=ft.Icons.REFRESH, visible=False)
    botones = ft.Row([btn_si, btn_no], alignment = ft.MainAxisAlignment.CENTER, spacing=20)

    # funciones para actualizar y correr el temporizador
    def update_timer_display():
        s = max(0, int(timer_seconds["value"]))
        mm = s // 60
        ss = s % 60
        timer_text.value = f"{mm:02d}:{ss:02d}"
        try:
            timer_text.update()
        except Exception:
            pass

    def timer_loop():
        # se ejecuta en hilo separado
        while True:
            # si el estado es final, parar
            if estado.get("actual") == "final_bueno":
                break
            if timer_seconds["value"] <= 0:
                # tiempo agotado -> finalizar
                try:
                    final_bueno()
                except Exception:
                    pass
                break
            time.sleep(1)
            timer_seconds["value"] -= 1
            update_timer_display()

    # contenedor para la referencia del hilo del temporizador
    timer_thread = {"obj": None}

    def start_timer_thread():
        """Inicia el hilo del temporizador si no está ya en ejecución."""
        if timer_thread["obj"] is None or not timer_thread["obj"].is_alive():
            t = threading.Thread(target=timer_loop, daemon=True)
            timer_thread["obj"] = t
            t.start()

    # iniciar hilo del temporizador (daemon)
    start_timer_thread()
    
    def mostrar_inicio():
        estado["actual"] = "inicio"
        page.bgcolor = None
        texto.value = "¿El primer procesador fue el Intel 4004?"
        imagen.visible = False
        btn_si.visible = True
        btn_no.visible = True
        btn_reset.visible = False
        page.update()
        
    def a_pregunta2_si():
        estado["actual"] = "p2_si"
        texto.value = "¿La mayoria de los procesadores fueron hechos por intel?"
        imagen.visible = False
        page.update()
        
    def a_pregunta3_si():
        estado["actual"] = "p3_si"
        texto.value = "¿Intel 15ª es uno de los primeros en salir de todos?"
        imagen.visible = False
        page.update()
        
    def a_pregunta4_si():
        estado["actual"] = "p4_si"
        texto.value = "¿los procesadores 8086 y 8088 fueron sacados 1 año uno del otro?"
        imagen.visible = False
        page.update()
        
    def a_pregunta5_si():
        estado["actual"] = "p5_si"
        texto.value = "¿AMD K5 fue el primer procesador importante no fabricado por Intel?"
        imagen.visible = False
        page.update()
        
    def a_pregunta6_si():
        estado["actual"] = "p6_si"
        texto.value = "¿Federico Faggin fue el creador de los primeros procesadores de intel?"
        imagen.visible = False
        page.update()
        
    def a_pregunta7_si():
        estado["actual"] = "p7_si"
        texto.value = "¿Intel Pentium fue el primer procesador de gama media?"
        imagen.visible = False
        page.update()
        
    def a_pregunta8_si():
        estado["actual"] = "p8_si"
        texto.value = "¿Intel Core i7 fue uno de los peores procesadores?"
        imagen.visible = False
        page.update()
        
    def a_pregunta9_si():
        estado["actual"] = "p9_si"
        texto.value = "¿el procesador Intel Core i9 fue de gama baja?"
        imagen.visible = False
        page.update()
        
    def a_pregunta10_si():
        estado["actual"] = "p10_si"
        texto.value = "Intel fue uno de los mejores fabricantes de procesadores"
        imagen.visible = False
        page.update()
        
    def final_bueno():
        estado["actual"] = "final_bueno"
        texto.value = f"has finalizado el reto con exito, este es tu puntaje final: {puntos['value']}"
        page.bgcolor = ft.Colors.GREEN_100
        btn_si.visible = False
        btn_no.visible = False
        btn_reset.visible = True
        page.update()
        
    
    def cambiar_puntos(delta: int):
        """Ajusta puntos y el temporizador en segundos.
        +1 punto -> +2s
        -1 punto -> -3s
        Actualiza la visual del puntaje y del timer.
        """
        puntos["value"] += delta
        if delta > 0:
            timer_seconds["value"] += 2 * delta
        elif delta < 0:
            timer_seconds["value"] = max(0, timer_seconds["value"] - 3 * abs(delta))
        puntaje_text.value = f"Puntos: {puntos['value']}"
        puntaje_text.update()
        update_timer_display()

    def on_si(e):
        if estado["actual"] == "inicio":
            a_pregunta2_si()
            cambiar_puntos(1)
            sonido_suma()
            parpadeo_verde()
        elif estado["actual"] == "p2_si":
            a_pregunta3_si()
            cambiar_puntos(1)
            sonido_suma()
            parpadeo_verde()
        elif estado["actual"] == "p3_si":
            a_pregunta4_si()
            cambiar_puntos(-1)
            sonido_resta()
            parpadeo_rojo()
        elif estado["actual"] == "p4_si":
            a_pregunta5_si()
            cambiar_puntos(1)
            sonido_suma()
            parpadeo_verde()
        elif estado["actual"] == "p5_si":
            a_pregunta6_si()
            cambiar_puntos(-1)
            sonido_resta()
            parpadeo_rojo()
        elif estado["actual"] == "p6_si":
            a_pregunta7_si()
            cambiar_puntos(1)
            sonido_suma()
            parpadeo_verde()
        elif estado["actual"] == "p7_si":
            a_pregunta8_si()
            cambiar_puntos(1)
            sonido_suma()
            parpadeo_verde()
        elif estado["actual"] == "p8_si":
            a_pregunta9_si()
            cambiar_puntos(-1)
            sonido_resta()
            parpadeo_rojo()
        elif estado["actual"] == "p9_si":
            a_pregunta10_si()
            cambiar_puntos(-1)
            sonido_resta()
            parpadeo_rojo()
        elif estado["actual"] == "p10_si":
            cambiar_puntos(1)
            sonido_suma()
            parpadeo_verde()
            final_bueno()
        
    def on_no(e):
        if estado["actual"] == "inicio":
            a_pregunta2_si()
            cambiar_puntos(-1)
            sonido_resta()
            parpadeo_rojo()
        elif estado["actual"] == "p2_si":
            a_pregunta3_si()
            cambiar_puntos(-1)
            sonido_resta()
            parpadeo_rojo()
        elif estado["actual"] == "p3_si":
            a_pregunta4_si()
            cambiar_puntos(1)
            sonido_suma()
            parpadeo_verde()
        elif estado["actual"] == "p4_si":
            a_pregunta5_si()
            cambiar_puntos(-1)
            sonido_resta()
            parpadeo_rojo()
        elif estado["actual"] == "p5_si":
            # respuesta 'Falso' en la pregunta 5 -> avanzar a la siguiente pregunta
            a_pregunta6_si()
            cambiar_puntos(1)
            sonido_suma()
        elif estado["actual"] == "p6_si":
            # 'Falso' en pregunta 6: avanzar a la pregunta 7 y penalizar
            a_pregunta7_si()
            cambiar_puntos(-1)
            sonido_resta()
            parpadeo_rojo()
        elif estado["actual"] == "p7_si":
            # 'Falso' en pregunta 7: avanzar a la pregunta 8 y penalizar
            a_pregunta8_si()
            cambiar_puntos(-1)
            sonido_resta()
            parpadeo_rojo()
        
        elif estado["actual"] == "p8_si":
            a_pregunta9_si()
            cambiar_puntos(1)
            sonido_suma()
            parpadeo_verde()
            
        elif estado["actual"] == "p9_si":
            a_pregunta10_si()
            cambiar_puntos(1)
            sonido_suma()
            parpadeo_verde()
        elif estado["actual"] == "p10_si":
            # 'Falso' en la última pregunta: finalizar con penalización
            cambiar_puntos(-1)
            sonido_resta()
            parpadeo_rojo()
            final_bueno()
        else:
            # rama por defecto para depuración: si no coincide ninguna condición
            page.snack_bar = ft.SnackBar(ft.Text(f"Estado actual: {estado['actual']} (on_no no reconoció la pregunta)"))
            page.snack_bar.open = True
            page.update()
            
    def on_reset(e):
        # resetear puntaje y estado
        puntos["value"] = 0
        puntaje_text.value = f"Puntos: {puntos['value']}"
        puntaje_text.update()
        # reiniciar temporizador a 60 segundos y actualizar visual
        timer_seconds["value"] = 60
        update_timer_display()
        mostrar_inicio()
        # (re)iniciar el hilo del temporizador si es necesario
        try:
            start_timer_thread()
        except Exception:
            pass
        
    btn_si.on_click = on_si
    btn_no.on_click = on_no
    btn_reset.on_click = on_reset
    
    page.add(ft.Column([header, puntaje_text, texto, imagen, botones, btn_reset], alignment=ft.MainAxisAlignment.START, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=16, expand=True))
    
    mostrar_inicio()
ft.app(target=main)
