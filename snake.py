import random
import time
import turtle
#Muy buenas todos guapisimos aqui mich777 y les presenta su primer videojuego
# Si ven comentarios es para cuando lo suba a mi estado ok?


class juego_serpiente:

  def __init__(self, ancho=600, altura=600, color="green"):
    self.alto = altura
    self.ancho = ancho
    self.game_over_activo = False

    # Primero papus esto es para la pantalla
    self.pantalla = turtle.Screen()
    self.pantalla.title("Juego viborita pro max")
    self.pantalla.bgcolor(color)
    self.pantalla.setup(ancho, altura)
    self.pantalla.tracer(0)

    # Cuadrícula de fondo
    self.dibujar_cuadricula()

    # La viborita
    self.serpiente = turtle.Turtle()
    self.serpiente.speed(0)
    self.serpiente.color("gold")
    self.serpiente.shape("square")
    self.serpiente.penup()
    self.serpiente.goto(0, 0)

    # Texto de puntaje y el record
    self.texto = turtle.Turtle()
    self.texto.shape("square")
    self.texto.speed(0)
    self.texto.color("white")
    self.texto.penup()
    self.texto.hideturtle()
    self.texto.goto(0, (altura / 2) - 40)

    # Texto para Game Over
    self.texto_game_over = turtle.Turtle()
    self.texto_game_over.speed(0)
    self.texto_game_over.color("white")
    self.texto_game_over.penup()
    self.texto_game_over.hideturtle()

    # La serpiente debe comer no puede morir de hambre
    self.comida = turtle.Turtle()
    self.comida.speed(0)
    self.comida.shape("circle")
    self.comida.color("red")
    self.comida.penup()
    self.comida.goto(0, 100)

    # puntaje y record
    self.puntaje = 0
    self.record = 0
    self.cuerpo = []

    # Ahora la direccion pues se debe mover :v
    self.direccion = None

    # Para que se mueva con las teclas
    self.pantalla.listen()
    self.pantalla.onkeypress(self.arriba, "w")
    self.pantalla.onkeypress(self.abajo, "s")
    self.pantalla.onkeypress(self.derecha, "d")
    self.pantalla.onkeypress(self.izquierda, "a")
    self.pantalla.onkeypress(self.reiniciar_con_r, "r")

    self.imprimir_puntaje()
    # hay que poner delay para la serpiente no se mueva tan rapido
    self.delay = 0.1

  # Esto si lo hizo la ia perdon las cuadriculas no me salian todo lo demas lo hice yo
  def dibujar_cuadricula(self, color_linea="#2d2d2d"):
    paso = 20
    self.cuadricula = turtle.Turtle()
    self.cuadricula.speed(0)
    self.cuadricula.color(color_linea)
    self.cuadricula.hideturtle()
    self.cuadricula.pensize(1)

    mitad_x = self.ancho // 2
    mitad_y = self.alto // 2

    for x in range(-mitad_x, mitad_x + 1, paso):
      self.cuadricula.penup()
      self.cuadricula.goto(x, -mitad_y)
      self.cuadricula.pendown()
      self.cuadricula.goto(x, mitad_y)

    for y in range(-mitad_y, mitad_y + 1, paso):
      self.cuadricula.penup()
      self.cuadricula.goto(-mitad_x, y)
      self.cuadricula.pendown()
      self.cuadricula.goto(mitad_x, y)

  def mostrar_game_over(self, puntaje_final):
    self.game_over_activo = True
    self.direccion = None
    self.texto_game_over.clear()
    self.texto_game_over.goto(0, 30)
    self.texto_game_over.write(
        "¡GAME OVER!", align="center", font=("Courier", 28, "bold")
    )
    self.texto_game_over.goto(0, -5)
    self.texto_game_over.write(
        f"Puntaje final: {puntaje_final}",
        align="center",
        font=("Courier", 20, "normal"),
    )
    self.texto_game_over.goto(0, -40)
    self.texto_game_over.write(
        "Presiona R para reiniciar",
        align="center",
        font=("Courier", 16, "normal"),
    )

  def reiniciar_con_r(self):
    if self.game_over_activo:
      self.reinicio()

  def arriba(self):
    if not self.game_over_activo and self.direccion != "abajo":
      self.direccion = "arriba"

  def abajo(self):
    if not self.game_over_activo and self.direccion != "arriba":
      self.direccion = "abajo"

  def derecha(self):
    if not self.game_over_activo and self.direccion != "izquierda":
      self.direccion = "derecha"

  def izquierda(self):
    if not self.game_over_activo and self.direccion != "derecha":
      self.direccion = "izquierda"

  def moverse(self):
    if self.game_over_activo or self.direccion is None:
      return

    hx, hy = self.serpiente.xcor(), self.serpiente.ycor()
    for i in range(len(self.cuerpo) - 1, 0, -1):
      x = self.cuerpo[i - 1].xcor()
      y = self.cuerpo[i - 1].ycor()
      self.cuerpo[i].goto(x, y)

    if len(self.cuerpo) > 0:
      self.cuerpo[0].goto(hx, hy)

    if self.direccion == "arriba":
      self.serpiente.sety(hy + 20)
    elif self.direccion == "abajo":
      self.serpiente.sety(hy - 20)
    elif self.direccion == "derecha":
      self.serpiente.setx(hx + 20)
    elif self.direccion == "izquierda":
      self.serpiente.setx(hx - 20)

  def jugar(self):
    try:
      while True:
        self.pantalla.update()
        if not self.game_over_activo:
          self.colision_borde()
          self.comer()
          self.colision_cuerpo()
          self.moverse()
        time.sleep(self.delay)
    except turtle.Terminator:
      pass

  def colision_borde(self):
    bxcor = (self.ancho // 2) - 10
    bycor = (self.alto // 2) - 10
    if (
        self.serpiente.xcor() > bxcor
        or self.serpiente.xcor() < -bxcor
        or self.serpiente.ycor() > bycor
        or self.serpiente.ycor() < -bycor
    ):
      self.mostrar_game_over(self.puntaje)

  def colision_cuerpo(self):
    for s in self.cuerpo:
      if s.distance(self.serpiente) < 20:
        self.mostrar_game_over(self.puntaje)

  def comer(self):
    if self.serpiente.distance(self.comida) < 20:
      paso = 20
      max_x = ((self.ancho // 2) - paso) // paso
      max_y = ((self.alto // 2) - paso) // paso

      x = random.randint(-max_x, max_x) * paso
      y = random.randint(-max_y, max_y) * paso
      self.comida.goto(x, y)

      if self.delay > 0.02:
        self.delay -= 0.001

      self.puntaje += 10
      if self.puntaje > self.record:
        self.record = self.puntaje
      self.incrementar_tamaño()
      self.imprimir_puntaje()

  def incrementar_tamaño(self):
    self.segmento = turtle.Turtle()
    self.segmento.speed(0)
    self.segmento.shape("square")
    self.segmento.color("yellow")
    self.segmento.penup()
    self.cuerpo.append(self.segmento)

  def imprimir_puntaje(self):
    self.texto.clear()
    self.texto.write(
        "Puntos: {} Record: {}".format(self.puntaje, self.record),
        align="center",
        font=("Courier", 24, "normal"),
    )

  def reinicio(self):
    # Reiniciamos todo
    self.texto_game_over.clear()
    self.game_over_activo = False
    self.serpiente.goto(0, 0)
    self.direccion = None
    self.delay = 0.1
    for e in self.cuerpo:
      e.ht()

    self.cuerpo.clear()
    if self.puntaje > self.record:
      self.record = self.puntaje
    self.puntaje = 0
    self.imprimir_puntaje()


juego = juego_serpiente()
juego.jugar()