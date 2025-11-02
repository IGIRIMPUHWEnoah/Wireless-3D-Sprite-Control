# === Python 3D Sprite Controller via Bluetooth ===
# Libraries: pyserial, vpython

import serial
from vpython import sphere, vector, rate, color

# --- Setup Bluetooth Serial Connection ---
# Replace 'COM5' with your actual HC-05 port
bt = serial.Serial('COM5', 9600, timeout=1)

# --- Create 3D Object (Sprite) ---
ball = sphere(pos=vector(0, 0, 0), radius=0.5, color=color.cyan)
velocity = vector(0, 0, 0)

# Movement sensitivity
speed = 0.05

print("Connected to Bluetooth. Move the joystick to control the 3D ball.")

# --- Main Loop ---
while True:
    try:
        line = bt.readline().decode().strip()
        if not line:
            continue
        parts = line.split(':')
        if len(parts) == 3:
            x, y, button = parts
            x = int(x)
            y = int(y)

            # Map joystick values to velocity
            velocity.x = (x / 100.0) * speed
            velocity.y = (y / 100.0) * speed

            # Update position
            ball.pos.x += velocity.x
            ball.pos.y += velocity.y

            # If button pressed → reset position
            if button == '0':
                ball.pos = vector(0, 0, 0)

            rate(60)  # 60 FPS
    except Exception as e:
        print("Error:", e)
        break
