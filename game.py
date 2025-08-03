def main():
    import pygame
    import cv2
    import os
    import random
    from hand_gesture import HandDetector
    import threading

    pygame.init()
    WIDTH, HEIGHT = 800, 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Gesture Game")

    bg = pygame.image.load("assets/background/bgr.jpeg")
    bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

    character = pygame.image.load("assets/character/bear.png")
    character = pygame.transform.scale(character, (80, 80))
    char_rect = character.get_rect()
    char_rect.x = 100
    char_rect.y = 300

    obstacle_images = [
        pygame.image.load("assets/obstacle/bebek.png"),
        pygame.image.load("assets/obstacle/dog.png"),
        pygame.image.load("assets/obstacle/heels.png"),
        pygame.image.load("assets/obstacle/lip.png")
    ]
    for i in range(len(obstacle_images)):
        obstacle_images[i] = pygame.transform.scale(obstacle_images[i], (60, 60))

    obstacles = []
    current_gesture = "None"
    prev_gesture = "None"

    def gesture_detection():
        nonlocal current_gesture
        cap = cv2.VideoCapture(0)
        detector = HandDetector()
        while True:
            ret, frame = cap.read()
            if not ret:
                continue
            frame = cv2.flip(frame, 1)
            frame, gesture = detector.detect_gesture(frame)
            current_gesture = gesture
            cv2.imshow("Hand Detection", frame)
            if cv2.waitKey(1) == ord('q'):
                break
        cap.release()
        cv2.destroyAllWindows()

    gesture_thread = threading.Thread(target=gesture_detection)
    gesture_thread.daemon = True
    gesture_thread.start()

    def spawn_obstacle():
        img = random.choice(obstacle_images)
        rect = img.get_rect()
        rect.x = WIDTH + random.randint(200, 300)
        rect.y = 310
        return [img, rect]

    def show_countdown():
        font = pygame.font.SysFont("arial", 72)
        for count in ["3", "2", "1", "Go!"]:
            screen.blit(bg, (0, 0))
            text = font.render(count, True, (255, 105, 180))
            text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(text, text_rect)
            pygame.display.update()
            pygame.time.delay(800)

    show_countdown()

    clock = pygame.time.Clock()
    running = True
    jump = False
    velocity = 0
    gravity = 0.6
    score = 0
    first_obstacle_time = pygame.time.get_ticks() + 5000
    obstacle_delay = 2500
    last_spawn_time = 0

    while running:
        clock.tick(30)
        screen.blit(bg, (0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        # ✅ DETEKSI GESTURE
        if current_gesture == "Fist" and prev_gesture != "Fist" and not jump:
            jump = True
            velocity = -21

        # ✅ PROSES LOMPAT
        if jump:
            char_rect.y += velocity
            velocity += gravity
            if char_rect.y >= 300:
                char_rect.y = 300
                jump = False

        # ✅ SIMPAN GESTURE SEBELUMNYA
        prev_gesture = current_gesture

        # ✅ SPAWN OBSTACLE
        now = pygame.time.get_ticks()
        if now > first_obstacle_time and now - last_spawn_time > obstacle_delay and len(obstacles) == 0:
            obstacles.append(spawn_obstacle())
            last_spawn_time = now

        for obs in obstacles[:]:
            obs[1].x -= 5
            screen.blit(obs[0], obs[1])
            if obs[1].x < -60:
                obstacles.remove(obs)
                score += 1
            if char_rect.colliderect(obs[1]):
                running = False

        screen.blit(character, char_rect)

        font = pygame.font.SysFont("arial", 24)
        text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(text, (10, 10))

        pygame.display.update()

    # ✅ GAME OVER
    font = pygame.font.SysFont("arial", 64)
    text = font.render("Game Over", True, (255, 0, 0))
    screen.blit(text, text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30)))

    small_font = pygame.font.SysFont("arial", 32)
    restart_text = small_font.render("Press R to Restart or ESC to Quit", True, (255, 255, 255))
    screen.blit(restart_text, restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))
    pygame.display.update()

    # ✅ TUNGGU INPUT ULANG
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main()
                    return
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()

main()




# import pygame
# import cv2
# import random
# import os
# import time
# from hand_gesture import HandGestureDetector
# import threading

# # Inisialisasi pygame
# pygame.init()
# WIDTH, HEIGHT = 800, 400
# win = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Gesture Game")

# # Load aset
# bg = pygame.image.load("assets/background/bgr.jpeg")
# bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

# char_img = pygame.image.load("assets/character/bear.png")
# char_img = pygame.transform.scale(char_img, (100, 100))

# obstacle_folder = "assets/obstacle"
# obstacle_imgs = []
# for fname in os.listdir(obstacle_folder):
#     if fname.endswith((".png", ".jpg", ".jpeg")):
#         img = pygame.image.load(os.path.join(obstacle_folder, fname))
#         img = pygame.transform.scale(img, (50, 50))
#         obstacle_imgs.append(img)

# # Font
# font = pygame.font.SysFont(None, 60)
# small_font = pygame.font.SysFont(None, 36)

# # Fungsi efek blink
# def draw_blink(x, y):
#     for _ in range(3):
#         r = random.randint(2, 5)
#         color = (255, random.randint(150, 255), random.randint(150, 255))
#         offset_x = random.randint(-8, 8)
#         offset_y = random.randint(-8, 8)
#         pygame.draw.circle(win, color, (x + offset_x, y + offset_y), r)

# # Fungsi countdown sebelum game mulai
# def show_countdown():
#     pink = (255, 105, 180)
#     for i in range(3, 0, -1):
#         win.fill((255, 255, 255))
#         win.blit(bg, (0, 0))
#         count_text = font.render(str(i), True, pink)
#         win.blit(count_text, (WIDTH // 2 - 20, HEIGHT // 2 - 40))
#         pygame.display.update()
#         time.sleep(1)
#     win.fill((255, 255, 255))
#     go_text = font.render("GO!", True, pink)
#     win.blit(go_text, (WIDTH // 2 - 50, HEIGHT // 2 - 40))
#     pygame.display.update()
#     time.sleep(1)

# # Fungsi jendela gesture (OpenCV)
# def show_gesture_window(detector):
#     cap2 = cv2.VideoCapture(0)
#     while True:
#         ret, frame = cap2.read()
#         if not ret:
#             break

#         gesture = detector.get_gesture(frame)
#         if gesture:
#             cv2.putText(frame, f"Gesture: {gesture}", (10, 30),
#                         cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

#         cv2.imshow("Gesture Window", frame)
#         if cv2.waitKey(1) & 0xFF == ord('q'):
#             break

#     cap2.release()
#     cv2.destroyAllWindows()

# # Karakter
# char_x, char_y = 100, 300
# char_jump = False
# jump_vel = 0
# gravity = 1.2
# jump_strength = -28

# # Obstacle
# obstacles = []

# def spawn_obstacle():
#     img = random.choice(obstacle_imgs)
#     rect = img.get_rect(midbottom=(WIDTH + 50, 325))  # Disesuaikan posisi bawahnya
#     return (img, rect)

# # Kamera utama
# cap = cv2.VideoCapture(0)
# detector = HandGestureDetector()

# # Jalankan jendela gesture di thread terpisah
# gesture_thread = threading.Thread(target=show_gesture_window, args=(detector,), daemon=True)
# gesture_thread.start()

# # Clock
# clock = pygame.time.Clock()

# # Countdown sebelum mulai
# show_countdown()

# # Game Loop
# run = True
# spawn_timer = 0
# gesture = "fist"

# while run:
#     win.blit(bg, (0, 0))

#     # Kamera utama & gesture
#     ret, frame = cap.read()
#     if ret:
#         gesture_detected = detector.get_gesture(frame)
#         if gesture_detected:
#             gesture = gesture_detected

#     # Kontrol lompatan
#     if gesture == "open" and not char_jump:
#         char_jump = True
#         jump_vel = jump_strength

#     if char_jump:
#         char_y += jump_vel
#         jump_vel += gravity
#         if char_y >= 300:
#             char_y = 300
#             char_jump = False

#     # Gambar karakter dan efek
#     win.blit(char_img, (char_x, char_y))
#     draw_blink(char_x + 50, char_y + 50)

#     # Obstacle spawn
#     spawn_timer += 1
#     if spawn_timer > 90:
#         obstacles.append(spawn_obstacle())
#         spawn_timer = 0

#     # Update obstacle
#     for obs in obstacles[:]:
#         obs[1].x -= 6
#         win.blit(obs[0], obs[1])
#         if obs[1].x < -50:
#             obstacles.remove(obs)
#         if obs[1].colliderect(pygame.Rect(char_x, char_y, 100, 100)):
#             text = small_font.render("Game Over!", True, (255, 0, 0))
#             win.blit(text, (WIDTH // 2 - 80, HEIGHT // 2))
#             pygame.display.update()
#             pygame.time.delay(2000)
#             run = False

#     # Event quit
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             run = False

#     pygame.display.update()
#     clock.tick(30)

# cap.release()
# pygame.quit()
