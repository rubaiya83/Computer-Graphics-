from OpenGL.GL import *
from OpenGL.GLUT import *
import random
import math
import time

#GAME STATE
player_x = 0
ball_x = random.randint(-200, 200)
ball_y = 200

score = 0
game_over = False

#START STATE
game_started = False
countdown = 3
last_time = time.time()

#CLIPPING WINDOW
clip_left, clip_right = -200, 200
clip_bottom, clip_top = -200, 200

#LINE & SHAPE DRAWING
def draw_rect(x, y, w, h):
    glBegin(GL_QUADS)
    glVertex2f(x, y)
    glVertex2f(x + w, y)
    glVertex2f(x + w, y - h)
    glVertex2f(x, y - h)
    glEnd()

def draw_circle(r):
    glBegin(GL_TRIANGLE_FAN)
    glVertex2f(0, 0)

    for i in range(361):
        a = math.radians(i)
        glVertex2f(r * math.cos(a), r * math.sin(a))

    glEnd()

#COLOR FILL
def draw_background():
    glBegin(GL_QUADS)

    glColor3f(0.1, 0.1, 0.3)
    glVertex2f(-250, 250)

    glColor3f(0.0, 0.0, 0.0)
    glVertex2f(250, 250)

    glColor3f(0.0, 0.0, 0.0)
    glVertex2f(250, -250)

    glColor3f(0.05, 0.05, 0.2)
    glVertex2f(-250, -250)

    glEnd()

#LINE CLIPPING (VISUAL)
def draw_clipping_box():
    glColor3f(0, 1, 1)
    glBegin(GL_LINE_LOOP)
    glVertex2f(clip_left, clip_bottom)
    glVertex2f(clip_right, clip_bottom)
    glVertex2f(clip_right, clip_top)
    glVertex2f(clip_left, clip_top)
    glEnd()

#2D TRANSFORMATION
def draw_ball_transformed(x, y):
    glPushMatrix()

    glTranslatef(x, y, 0)
    glRotatef(y % 360, 0, 0, 1)

    glColor3f(1.0, 0.3, 0.3)
    draw_circle(10)

    glPopMatrix()

#DISPLAY
def display():
    glClear(GL_COLOR_BUFFER_BIT)

    draw_background()
    draw_clipping_box()

    global countdown

    #START SCREEN
    if not game_started:
        glColor3f(1, 1, 1)

        if countdown > 0:
            glRasterPos2f(-10, 0)
            for ch in str(countdown):
                glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

        glutSwapBuffers()
        return

    #GAME OVER
    if game_over:
        glColor3f(1, 0.3, 0.3)

        glRasterPos2f(-60, 40)
        for ch in "GAME OVER":
            glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

        glColor3f(1, 1, 1)

        text = f"Final Score: {score}"
        glRasterPos2f(-80, 0)
        for ch in text:
            glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

        glutSwapBuffers()
        return

    #PLAYER
    glColor3f(0.3, 1, 0.3)
    draw_rect(player_x, -180, 60, 20)

    # BALL
    draw_ball_transformed(ball_x, ball_y)

    #SCORE
    glColor3f(1, 1, 1)
    glRasterPos2f(-230, 220)
    for ch in f"Score: {score}":
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

    glutSwapBuffers()

#START TIMER
def update_start():
    global countdown, game_started, last_time

    if game_started:
        return

    current = time.time()

    if current - last_time >= 1:
        last_time = current
        countdown -= 1

        if countdown <= 0:
            game_started = True

#GAME LOOP
def update(value):
    global ball_y, ball_x, score, game_over

    glutTimerFunc(30, update, 0)

    update_start()

    if not game_started or game_over:
        glutPostRedisplay()
        return

    ball_y -= 5

    if ball_y <= -160:
        if player_x <= ball_x <= player_x + 60:
            score += 1
        else:
            game_over = True

        if not game_over:
            ball_x = random.randint(-200, 200)
            ball_y = 200

    glutPostRedisplay()

#MOVEMENT
def special_keys(key, x, y):
    global player_x

    if not game_started or game_over:
        return

    if key == GLUT_KEY_LEFT:
        player_x -= 20

    if key == GLUT_KEY_RIGHT:
        player_x += 20

#RESTART (ADDED ONLY)
def keyboard(key, x, y):
    global player_x, ball_x, ball_y, score, game_over
    global game_started, countdown, last_time

    if key == b'\r':   # ENTER KEY
        if game_over:
            player_x = 0
            ball_x = random.randint(-200, 200)
            ball_y = 200
            score = 0
            game_over = False

            game_started = False
            countdown = 3
            last_time = time.time()

#INIT
def init():
    glClearColor(0, 0, 0, 1)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-250, 250, -250, 250, -1, 1)

#MAIN
glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
glutInitWindowSize(600, 600)
glutCreateWindow(b"CG Project")

init()

glutDisplayFunc(display)
glutSpecialFunc(special_keys)
glutKeyboardFunc(keyboard)
glutTimerFunc(30, update, 0)

glutMainLoop()