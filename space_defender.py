import pygame
import math
import random
from pygame.locals import *

# Inicialización de Pygame y mixer
pygame.init()
pygame.mixer.init()

# Configuración de pantalla
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Nave Espacial 3D con IA - Modo Extremo")

# Colores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 50, 50)
GREEN = (50, 255, 50)
BLUE = (50, 100, 255)
PURPLE = (180, 70, 200)
YELLOW = (255, 255, 50)
CYAN = (0, 200, 200)
ORANGE = (255, 150, 50)
DARK_BLUE = (20, 30, 60)
LIGHT_BLUE = (100, 150, 255)
DARK_GRAY = (40, 40, 40)
LIGHT_GRAY = (180, 180, 180)
METAL_COLOR = (150, 160, 180)
DARK_METAL = (80, 90, 110)

# Clase para gestión de sonidos
class SoundManager:
    def __init__(self):
        self.sounds = {}
        self.music_volume = 0.5
        self.sound_volume = 0.7
        self.load_sounds()
        
    def load_sounds(self):
        """Carga todos los efectos de sonido"""
        try:
            self.sounds['laser'] = self.create_laser_sound()
            self.sounds['explosion'] = self.create_explosion_sound()
            self.sounds['engine'] = self.create_engine_sound()
            self.sounds['hit'] = self.create_hit_sound()
            self.sounds['level_up'] = self.create_level_up_sound()
            self.sounds['game_over'] = self.create_game_over_sound()
            self.sounds['select'] = self.create_select_sound()
            
        except Exception as e:
            print(f"Error cargando sonidos: {e}")
            self.create_fallback_sounds()
    
    def create_laser_sound(self):
        """Crea sonido de láser proceduralmente"""
        sample_rate = 44100
        duration = 0.2
        samples = int(sample_rate * duration)
        buffer = bytearray()
        
        for i in range(samples):
            t = float(i) / sample_rate
            freq = 800 - 600 * t
            wave = math.sin(2 * math.pi * freq * t)
            
            if t < 0.05:
                envelope = t / 0.05
            else:
                envelope = 1.0 - (t - 0.05) / 0.15
            
            noise = random.uniform(-0.1, 0.1)
            sample = wave * envelope * 0.3 + noise * 0.1
            sample = max(-1, min(1, sample))
            
            sample_int = int(sample * 32767)
            buffer.extend([sample_int & 0xFF, (sample_int >> 8) & 0xFF])
        
        sound = pygame.mixer.Sound(buffer=bytes(buffer))
        sound.set_volume(0.3 * self.sound_volume)
        return sound
    
    def create_explosion_sound(self):
        """Crea sonido de explosión"""
        sample_rate = 44100
        duration = 0.8
        samples = int(sample_rate * duration)
        buffer = bytearray()
        
        for i in range(samples):
            t = float(i) / sample_rate
            
            freq1 = 100 - 80 * t
            freq2 = 200 - 150 * t
            wave1 = math.sin(2 * math.pi * freq1 * t)
            wave2 = math.sin(2 * math.pi * freq2 * t)
            
            noise_freq = 50 - 40 * t
            noise_wave = math.sin(2 * math.pi * noise_freq * t)
            
            if t < 0.1:
                envelope = t / 0.1
            else:
                envelope = max(0, 1.0 - (t - 0.1) / 0.7)
            
            white_noise = random.uniform(-0.5, 0.5) * (1.0 - t)
            
            sample = (wave1 * 0.3 + wave2 * 0.2 + noise_wave * 0.2 + white_noise) * envelope
            sample = max(-1, min(1, sample))
            
            sample_int = int(sample * 32767)
            buffer.extend([sample_int & 0xFF, (sample_int >> 8) & 0xFF])
        
        sound = pygame.mixer.Sound(buffer=bytes(buffer))
        sound.set_volume(0.6 * self.sound_volume)
        return sound
    
    def create_engine_sound(self):
        """Crea sonido de motor"""
        sample_rate = 44100
        duration = 0.5
        samples = int(sample_rate * duration)
        buffer = bytearray()
        
        for i in range(samples):
            t = float(i) / sample_rate
            
            base_freq = 120
            freq_variation = math.sin(2 * math.pi * 5 * t) * 10
            freq = base_freq + freq_variation
            
            wave = math.sin(2 * math.pi * freq * t)
            harmonic1 = math.sin(2 * math.pi * freq * 2 * t) * 0.3
            harmonic2 = math.sin(2 * math.pi * freq * 3 * t) * 0.2
            
            noise = random.uniform(-0.05, 0.05)
            
            sample = (wave + harmonic1 + harmonic2) * 0.2 + noise
            sample = max(-1, min(1, sample))
            
            sample_int = int(sample * 32767)
            buffer.extend([sample_int & 0xFF, (sample_int >> 8) & 0xFF])
        
        sound = pygame.mixer.Sound(buffer=bytes(buffer))
        sound.set_volume(0.1 * self.sound_volume)
        return sound
    
    def create_hit_sound(self):
        """Crea sonido de impacto"""
        sample_rate = 44100
        duration = 0.3
        samples = int(sample_rate * duration)
        buffer = bytearray()
        
        for i in range(samples):
            t = float(i) / sample_rate
            
            freq = 400 - 350 * t
            wave = math.sin(2 * math.pi * freq * t)
            envelope = 1.0 - (t / 0.3)
            
            sample = wave * envelope * 0.4
            sample = max(-1, min(1, sample))
            
            sample_int = int(sample * 32767)
            buffer.extend([sample_int & 0xFF, (sample_int >> 8) & 0xFF])
        
        sound = pygame.mixer.Sound(buffer=bytes(buffer))
        sound.set_volume(0.4 * self.sound_volume)
        return sound
    
    def create_level_up_sound(self):
        """Crea sonido de subida de nivel"""
        sample_rate = 44100
        duration = 1.0
        samples = int(sample_rate * duration)
        buffer = bytearray()
        
        for i in range(samples):
            t = float(i) / sample_rate
            
            if t < 0.3:
                freq = 300 + 200 * (t / 0.3)
            elif t < 0.6:
                freq = 500 + 200 * ((t - 0.3) / 0.3)
            else:
                freq = 700
            
            wave = math.sin(2 * math.pi * freq * t)
            
            if t < 0.8:
                envelope = 1.0
            else:
                envelope = 1.0 - (t - 0.8) / 0.2
            
            sample = wave * envelope * 0.3
            sample = max(-1, min(1, sample))
            
            sample_int = int(sample * 32767)
            buffer.extend([sample_int & 0xFF, (sample_int >> 8) & 0xFF])
        
        sound = pygame.mixer.Sound(buffer=bytes(buffer))
        sound.set_volume(0.5 * self.sound_volume)
        return sound
    
    def create_game_over_sound(self):
        """Crea sonido de game over"""
        sample_rate = 44100
        duration = 1.5
        samples = int(sample_rate * duration)
        buffer = bytearray()
        
        for i in range(samples):
            t = float(i) / sample_rate
            
            freq = 400 - 350 * t
            wave = math.sin(2 * math.pi * freq * t)
            envelope = 1.0 - (t / 1.5)
            
            sample = wave * envelope * 0.4
            sample = max(-1, min(1, sample))
            
            sample_int = int(sample * 32767)
            buffer.extend([sample_int & 0xFF, (sample_int >> 8) & 0xFF])
        
        sound = pygame.mixer.Sound(buffer=bytes(buffer))
        sound.set_volume(0.6 * self.sound_volume)
        return sound
    
    def create_select_sound(self):
        """Crea sonido de selección"""
        sample_rate = 44100
        duration = 0.2
        samples = int(sample_rate * duration)
        buffer = bytearray()
        
        for i in range(samples):
            t = float(i) / sample_rate
            
            if t < 0.1:
                freq = 400
            else:
                freq = 600
            
            wave = math.sin(2 * math.pi * freq * t)
            envelope = 1.0 - (t / 0.2)
            
            sample = wave * envelope * 0.3
            sample = max(-1, min(1, sample))
            
            sample_int = int(sample * 32767)
            buffer.extend([sample_int & 0xFF, (sample_int >> 8) & 0xFF])
        
        sound = pygame.mixer.Sound(buffer=bytes(buffer))
        sound.set_volume(0.4 * self.sound_volume)
        return sound
    
    def create_fallback_sounds(self):
        """Crea sonidos de fallback"""
        for sound_name in ['laser', 'explosion', 'hit', 'level_up', 'game_over', 'select']:
            self.sounds[sound_name] = pygame.mixer.Sound(buffer=bytes([0] * 1024))
    
    def play_sound(self, sound_name, loops=0):
        """Reproduce un efecto de sonido"""
        if sound_name in self.sounds:
            try:
                self.sounds[sound_name].play(loops)
            except:
                pass
    
    def stop_sound(self, sound_name):
        """Detiene un efecto de sonido"""
        if sound_name in self.sounds:
            try:
                self.sounds[sound_name].stop()
            except:
                pass
    
    def set_sound_volume(self, volume):
        """Ajusta volumen de efectos"""
        self.sound_volume = max(0, min(1, volume))
        for sound in self.sounds.values():
            sound.set_volume(self.sound_volume)

# Sistema de IA para predecir movimiento
class MovementPredictor:
    def __init__(self):
        self.player_positions = []
        self.max_history = 30
        self.prediction_time = 0.5
        
    def update_player_position(self, x, y, current_time):
        self.player_positions.append((x, y, current_time))
        if len(self.player_positions) > self.max_history:
            self.player_positions.pop(0)
            
        current_time = pygame.time.get_ticks()
        self.player_positions = [pos for pos in self.player_positions 
                               if current_time - pos[2] < 2000]
    
    def predict_position(self, current_time):
        if len(self.player_positions) < 5:
            return None
            
        recent_positions = self.player_positions[-5:]
        total_dx = 0
        total_dy = 0
        total_time = 0
        
        for i in range(1, len(recent_positions)):
            dx = recent_positions[i][0] - recent_positions[i-1][0]
            dy = recent_positions[i][1] - recent_positions[i-1][1]
            dt = (recent_positions[i][2] - recent_positions[i-1][2]) / 1000.0
            
            if dt > 0:
                total_dx += dx / dt
                total_dy += dy / dt
                total_time += 1
                
        if total_time == 0:
            return None
            
        avg_dx = total_dx / total_time
        avg_dy = total_dy / total_time
        
        last_pos = self.player_positions[-1]
        predicted_x = last_pos[0] + avg_dx * self.prediction_time
        predicted_y = last_pos[1] + avg_dy * self.prediction_time
        
        predicted_x = max(50, min(WIDTH - 50, predicted_x))
        predicted_y = max(50, min(HEIGHT - 50, predicted_y))
        
        return (predicted_x, predicted_y)
    
    def get_movement_pattern(self):
        if len(self.player_positions) < 10:
            return "random"
            
        positions = self.player_positions[-10:]
        total_distance = 0
        total_direction_changes = 0
        
        for i in range(1, len(positions)):
            dx1 = positions[i][0] - positions[i-1][0]
            dy1 = positions[i][1] - positions[i-1][1]
            
            if i > 1:
                dx2 = positions[i-1][0] - positions[i-2][0]
                dy2 = positions[i-1][1] - positions[i-2][1]
                dot_product = dx1 * dx2 + dy1 * dy2
                if dot_product < 0:
                    total_direction_changes += 1
            
            distance = math.sqrt(dx1**2 + dy1**2)
            total_distance += distance
        
        avg_distance = total_distance / 9
        direction_change_rate = total_direction_changes / 8
        
        if direction_change_rate > 0.6:
            return "erratic"
        elif avg_distance > 50:
            return "aggressive"
        else:
            return "cautious"

# Clase para botones
class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.current_color = color
        self.font = pygame.font.SysFont('Arial', 32)
        
    def draw(self, surface):
        pygame.draw.rect(surface, self.current_color, self.rect, border_radius=15)
        pygame.draw.rect(surface, WHITE, self.rect, 3, border_radius=15)
        
        text_surface = self.font.render(self.text, True, WHITE)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)
        
    def is_hovered(self, pos):
        return self.rect.collidepoint(pos)
    
    def update(self, pos):
        if self.is_hovered(pos):
            self.current_color = self.hover_color
        else:
            self.current_color = self.color

# Clase Player corregida
class Player:
    def __init__(self, sound_manager):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.z = 0
        self.size = 30
        self.speed = 5
        self.angle = 0
        self.tilt = 0
        self.roll = 0
        self.health = 100
        self.score = 0
        self.enemies_defeated = 0
        self.bullets = []
        self.last_shot = 0
        self.shoot_delay = 200
        self.color = BLUE
        self.engine_power = 0
        self.engine_pulse = 0
        self.sound_manager = sound_manager
        self.engine_sound_playing = False
        self.textures_loaded = False
        self.load_textures()
        
    def load_textures(self):
        try:
            self.create_procedural_textures()
            self.textures_loaded = True
        except Exception as e:
            print(f"Error cargando texturas: {e}")
            self.textures_loaded = False
    
    def create_procedural_textures(self):
        self.hull_texture = self.create_metal_texture(100, 100, (100, 120, 180))
        self.cockpit_texture = self.create_glass_texture(80, 60)
        self.detail_texture = self.create_detail_texture(60, 60)
        self.engine_texture = self.create_engine_texture(80, 80)
    
    def create_metal_texture(self, width, height, base_color):
        texture = pygame.Surface((width, height), pygame.SRCALPHA)
        for x in range(width):
            for y in range(height):
                noise = random.randint(-10, 10)
                shade = math.sin(x * 0.3) * math.sin(y * 0.3) * 20
                r = max(0, min(255, base_color[0] + noise + shade))
                g = max(0, min(255, base_color[1] + noise + shade))
                b = max(0, min(255, base_color[2] + noise + shade))
                if random.random() < 0.02:
                    r = min(255, r + 50)
                    g = min(255, g + 50)
                    b = min(255, b + 50)
                texture.set_at((x, y), (r, g, b, 255))
        return texture
    
    def create_glass_texture(self, width, height):
        texture = pygame.Surface((width, height), pygame.SRCALPHA)
        for x in range(width):
            for y in range(height):
                center_x, center_y = width // 2, height // 2
                dist = math.sqrt((x - center_x)**2 + (y - center_y)**2)
                max_dist = math.sqrt(center_x**2 + center_y**2)
                alpha = max(0, 200 - (dist / max_dist) * 150)
                blue_base = 200 + random.randint(-10, 10)
                green_base = 220 + random.randint(-10, 10)
                texture.set_at((x, y), (50, green_base, blue_base, int(alpha)))
        for _ in range(20):
            x = random.randint(10, width - 10)
            y = random.randint(10, height - 10)
            size = random.randint(2, 5)
            brightness = random.randint(200, 255)
            pygame.draw.circle(texture, (brightness, brightness, brightness, 150), (x, y), size)
        return texture
    
    def create_detail_texture(self, width, height):
        texture = pygame.Surface((width, height), pygame.SRCALPHA)
        texture.fill((80, 90, 110, 255))
        for i in range(0, width, 5):
            pygame.draw.line(texture, (120, 130, 150, 255), (i, 0), (i, height), 1)
        for i in range(0, height, 5):
            pygame.draw.line(texture, (120, 130, 150, 255), (0, i), (width, i), 1)
        return texture
    
    def create_engine_texture(self, width, height):
        texture = pygame.Surface((width, height), pygame.SRCALPHA)
        for x in range(width):
            for y in range(height):
                intensity = (x / width) * 100 + (y / height) * 50
                r = max(0, min(255, 30 + intensity))
                g = max(0, min(255, 40 + intensity))
                b = max(0, min(255, 50 + intensity))
                texture.set_at((x, y), (r, g, b, 255))
        center_x, center_y = width // 2, height // 2
        for i in range(3):
            radius = 10 + i * 5
            color = (100 + i * 20, 60 + i * 10, 40, 100)
            pygame.draw.circle(texture, color, (center_x, center_y), radius)
        return texture

    def draw_textured_polygon(self, surface, points, texture, texture_points=None):
        if len(points) < 3:
            return
        mask_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        pygame.draw.polygon(mask_surface, (255, 255, 255, 255), points)
        min_x = min(p[0] for p in points)
        max_x = max(p[0] for p in points)
        min_y = min(p[1] for p in points)
        max_y = max(p[1] for p in points)
        poly_width = max(1, max_x - min_x)
        poly_height = max(1, max_y - min_y)
        scaled_texture = pygame.transform.scale(texture, (int(poly_width), int(poly_height)))
        texture_pos = (min_x, min_y)
        textured_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        textured_surface.blit(scaled_texture, texture_pos)
        textured_surface.blit(mask_surface, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        surface.blit(textured_surface, (0, 0))
        pygame.draw.polygon(surface, WHITE, points, 1)

    def draw(self, surface):
        scale = 1 + self.z / 500
        base_points_3d = [
            (0, -self.size * 1.5, 0),
            (-self.size, self.size, -self.size * 0.3),
            (self.size, self.size, -self.size * 0.3),
            (0, self.size * 0.8, self.size * 0.4),
        ]
        
        transformed_points = []
        for point in base_points_3d:
            x, y, z = point
            rotated_x = x * math.cos(self.angle) - z * math.sin(self.angle)
            rotated_z = x * math.sin(self.angle) + z * math.cos(self.angle)
            rotated_y = y
            tilt_y = rotated_y * math.cos(self.tilt) - rotated_z * math.sin(self.tilt)
            tilt_z = rotated_y * math.sin(self.tilt) + rotated_z * math.cos(self.tilt)
            roll_x = rotated_x * math.cos(self.roll) - tilt_y * math.sin(self.roll)
            roll_y = rotated_x * math.sin(self.roll) + tilt_y * math.cos(self.roll)
            perspective_scale = 1 + tilt_z / 200
            screen_x = self.x + roll_x * scale * perspective_scale
            screen_y = self.y + roll_y * scale * perspective_scale
            transformed_points.append((screen_x, screen_y, tilt_z))
        
        faces = [
            [0, 1, 2],
            [0, 1, 3],
            [0, 2, 3],
            [1, 2, 3],
        ]
        
        for i, face in enumerate(faces):
            points_2d = [transformed_points[idx][:2] for idx in face]
            if self.textures_loaded:
                if i == 0:
                    self.draw_textured_polygon(surface, points_2d, self.hull_texture)
                elif i == 1 or i == 2:
                    self.draw_textured_polygon(surface, points_2d, self.detail_texture)
                else:
                    self.draw_textured_polygon(surface, points_2d, self.hull_texture)
            else:
                z_values = [transformed_points[idx][2] for idx in face]
                avg_z = sum(z_values) / len(z_values)
                brightness = max(0.4, min(1.0, 0.7 + avg_z / 150))
                face_color = (
                    int(self.color[0] * brightness),
                    int(self.color[1] * brightness),
                    int(self.color[2] * brightness)
                )
                pygame.draw.polygon(surface, face_color, points_2d)
                pygame.draw.polygon(surface, WHITE, points_2d, 1)
        
        self.draw_cockpit(surface, transformed_points, scale)
        self.draw_engine_effects(surface, scale)
        self.draw_navigation_lights(surface, transformed_points, scale)

    def draw_cockpit(self, surface, base_points, scale):
        if len(base_points) < 4:
            return
        cockpit_3d = [
            (0, -self.size * 0.8, self.size * 0.3),
            (-self.size * 0.4, -self.size * 0.3, self.size * 0.3),
            (self.size * 0.4, -self.size * 0.3, self.size * 0.3),
            (0, -self.size * 0.1, self.size * 0.5),
        ]
        
        cockpit_points = []
        for point in cockpit_3d:
            x, y, z = point
            rotated_x = x * math.cos(self.angle) - z * math.sin(self.angle)
            rotated_z = x * math.sin(self.angle) + z * math.cos(self.angle)
            tilt_y = y * math.cos(self.tilt) - rotated_z * math.sin(self.tilt)
            tilt_z = y * math.sin(self.tilt) + rotated_z * math.cos(self.tilt)
            roll_x = rotated_x * math.cos(self.roll) - tilt_y * math.sin(self.roll)
            roll_y = rotated_x * math.sin(self.roll) + tilt_y * math.cos(self.roll)
            perspective_scale = 1 + tilt_z / 200
            screen_x = self.x + roll_x * scale * perspective_scale
            screen_y = self.y + roll_y * scale * perspective_scale
            cockpit_points.append((screen_x, screen_y))
        
        if len(cockpit_points) >= 3:
            if self.textures_loaded:
                self.draw_textured_polygon(surface, cockpit_points, self.cockpit_texture)
            else:
                min_y = min(p[1] for p in cockpit_points)
                max_y = max(p[1] for p in cockpit_points)
                for y in range(int(min_y), int(max_y)):
                    if y < min_y or y > max_y:
                        continue
                    points_at_y = []
                    for p in cockpit_points:
                        points_at_y.append((p[0], y))
                    if len(points_at_y) >= 2:
                        left_x = min(p[0] for p in points_at_y)
                        right_x = max(p[0] for p in points_at_y)
                        alpha = 150 + int(50 * ((y - min_y) / (max_y - min_y)))
                        color = (100, 200, 255, alpha)
                        line_surface = pygame.Surface((int(right_x - left_x), 1), pygame.SRCALPHA)
                        line_surface.fill(color)
                        surface.blit(line_surface, (left_x, y))
                pygame.draw.polygon(surface, WHITE, cockpit_points, 1)

    def draw_engine_effects(self, surface, scale):
        if self.engine_power > 0:
            self.engine_pulse = (self.engine_pulse + 0.3) % (2 * math.pi)
            pulse_size = 1 + 0.3 * math.sin(self.engine_pulse)
            
            motor_base = []
            motor_3d = [
                (-self.size * 0.4, self.size * 1.1, -self.size * 0.2),
                (self.size * 0.4, self.size * 1.1, -self.size * 0.2),
                (0, self.size * 1.1, self.size * 0.1),
            ]
            
            for point in motor_3d:
                x, y, z = point
                rotated_x = x * math.cos(self.angle) - z * math.sin(self.angle)
                rotated_z = x * math.sin(self.angle) + z * math.cos(self.angle)
                tilt_y = y * math.cos(self.tilt) - rotated_z * math.sin(self.tilt)
                tilt_z = y * math.sin(self.tilt) + rotated_z * math.cos(self.tilt)
                roll_x = rotated_x * math.cos(self.roll) - tilt_y * math.sin(self.roll)
                roll_y = rotated_x * math.sin(self.roll) + tilt_y * math.cos(self.roll)
                perspective_scale = 1 + tilt_z / 200
                screen_x = self.x + roll_x * scale * perspective_scale
                screen_y = self.y + roll_y * scale * perspective_scale
                motor_base.append((screen_x, screen_y))
            
            if len(motor_base) == 3:
                if self.textures_loaded:
                    self.draw_textured_polygon(surface, motor_base, self.engine_texture)
                else:
                    pygame.draw.polygon(surface, DARK_GRAY, motor_base)
                pygame.draw.polygon(surface, LIGHT_GRAY, motor_base, 1)
            
            self.draw_engine_flames(surface, motor_base, scale, pulse_size)

    def draw_engine_flames(self, surface, motor_base, scale, pulse_size):
        flame_length = self.engine_power * 2 * pulse_size
        flame_points = []
        
        for i, base_point in enumerate(motor_base):
            direction_x = math.sin(self.angle) * 0.5
            direction_y = math.cos(self.tilt) * 0.8
            flame_x = base_point[0] + direction_x * flame_length
            flame_y = base_point[1] + direction_y * flame_length
            flame_points.append((flame_x, flame_y))
        
        if len(flame_points) == 3:
            for i in range(3):
                alpha = 200 - i * 50
                length_factor = 1.0 - i * 0.3
                current_flame_points = []
                
                for j, base_point in enumerate(motor_base):
                    direction_x = math.sin(self.angle) * 0.5
                    direction_y = math.cos(self.tilt) * 0.8
                    flame_x = base_point[0] + direction_x * flame_length * length_factor
                    flame_y = base_point[1] + direction_y * flame_length * length_factor
                    current_flame_points.append((flame_x, flame_y))
                
                if i == 0:
                    color = (255, 255, 0, alpha)
                elif i == 1:
                    color = (255, 150, 0, alpha)
                else:
                    color = (255, 50, 0, alpha)
                
                flame_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                pygame.draw.polygon(flame_surface, color, current_flame_points)
                surface.blit(flame_surface, (0, 0))

    def draw_navigation_lights(self, surface, points, scale):
        if len(points) >= 4:
            left_light = points[1]
            pygame.draw.circle(surface, RED, (int(left_light[0]), int(left_light[1])), int(4 * scale))
            right_light = points[2]
            pygame.draw.circle(surface, GREEN, (int(right_light[0]), int(right_light[1])), int(4 * scale))
            rear_light = points[3]
            pygame.draw.circle(surface, WHITE, (int(rear_light[0]), int(rear_light[1])), int(3 * scale))
    
    def move(self, keys):
        was_moving = self.engine_power > 0
        
        if keys[K_LEFT]:
            self.x -= self.speed
            self.angle = -0.3
            self.roll = -0.1
        elif keys[K_RIGHT]:
            self.x += self.speed
            self.angle = 0.3
            self.roll = 0.1
        else:
            self.angle *= 0.8
            self.roll *= 0.8
            
        if keys[K_UP]:
            self.y -= self.speed
            self.tilt = -0.3
            self.engine_power = 8
        elif keys[K_DOWN]:
            self.y += self.speed
            self.tilt = 0.3
            self.engine_power = 5
        else:
            self.tilt *= 0.8
            self.engine_power = max(0, self.engine_power - 0.5)
            
        if keys[K_q]:
            self.z -= self.speed * 2
        if keys[K_e]:
            self.z += self.speed * 2
            
        self.x = max(self.size, min(WIDTH - self.size, self.x))
        self.y = max(self.size, min(HEIGHT - self.size, self.y))
        self.z = max(-200, min(200, self.z))
        
        is_moving = self.engine_power > 0
        if is_moving and not was_moving:
            self.sound_manager.play_sound('engine', loops=-1)
            self.engine_sound_playing = True
        elif not is_moving and was_moving:
            self.sound_manager.stop_sound('engine')
            self.engine_sound_playing = False
        
    def shoot(self, current_time):
        if current_time - self.last_shot > self.shoot_delay:
            self.bullets.append(Bullet(self.x, self.y, self.z, self.angle))
            self.last_shot = current_time
            self.sound_manager.play_sound('laser')
            
    def update_bullets(self):
        bullets_to_remove = []
        for bullet in self.bullets:
            bullet.update()
            if bullet.x < 0 or bullet.x > WIDTH or bullet.y < 0 or bullet.y > HEIGHT:
                bullets_to_remove.append(bullet)
        
        for bullet in bullets_to_remove:
            if bullet in self.bullets:
                self.bullets.remove(bullet)
    
    # MÉTODO CORREGIDO
    def draw_bullets(self, surface):
        """Dibuja todas las balas del jugador"""
        for bullet in self.bullets:
            bullet.draw(surface)

# Clase para las balas
class Bullet:
    def __init__(self, x, y, z, angle):
        self.x = x
        self.y = y
        self.z = z
        self.speed = 10
        self.angle = angle
        self.size = 5
        self.color = YELLOW
        
    def update(self):
        self.x += math.sin(self.angle) * self.speed
        self.y -= math.cos(self.angle) * self.speed
        
    def draw(self, surface):
        scale = 1 + self.z / 500
        size = self.size * scale
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), int(size))
        pygame.draw.circle(surface, WHITE, (int(self.x), int(self.y)), int(size), 1)

# Clase para enemigos
class Enemy:
    def __init__(self, enemy_type="normal", movement_predictor=None, level=1, sound_manager=None):
        self.size = random.randint(20, 40)
        self.enemy_type = enemy_type
        self.movement_predictor = movement_predictor
        self.sound_manager = sound_manager
        
        self.x = random.randint(50, WIDTH - 50)
        self.y = -self.size
        self.z = random.randint(-50, 50)
        
        base_speed_normal = 1.7 + (level * 0.5)
        base_speed_follower = 1.3 + (level * 0.4)
        
        if enemy_type == "follower":
            self.speed = random.uniform(base_speed_follower, base_speed_follower + 2.0)
            self.color = RED
            self.health = 1
            self.aggressiveness = 0.3
            self.prediction_accuracy = 0.7
            self.last_prediction = None
            self.prediction_timer = 0
        else:
            self.speed = random.uniform(base_speed_normal, base_speed_normal + 3.0)
            self.color = random.choice([PURPLE, GREEN, ORANGE])
            self.health = 1
            
        self.direction_x = random.choice([-1, 1]) * random.uniform(1.0, 3.0)
        
    def update(self, player, current_time):
        if self.enemy_type == "follower" and self.movement_predictor:
            self.prediction_timer += 1
            
            if self.prediction_timer >= 17:
                predicted_pos = self.movement_predictor.predict_position(current_time)
                movement_pattern = self.movement_predictor.get_movement_pattern()
                self.last_prediction = predicted_pos
                self.prediction_timer = 0
                
                if movement_pattern == "erratic":
                    self.aggressiveness = 0.6
                    self.prediction_accuracy = 0.5
                elif movement_pattern == "aggressive":
                    self.aggressiveness = 0.7
                    self.prediction_accuracy = 0.9
                else:
                    self.aggressiveness = 0.8
                    self.prediction_accuracy = 0.7
            
            target_x, target_y = player.x, player.y
            
            if self.last_prediction and random.random() < self.prediction_accuracy:
                target_x, target_y = self.last_prediction
            
            dx = target_x - self.x
            dy = target_y - self.y
            dist = max(0.1, math.sqrt(dx*dx + dy*dy))
            
            speed_multiplier = 1.1 + self.aggressiveness * 0.8
            follow_strength = 0.5 + self.aggressiveness * 0.4
            
            self.x += (dx / dist) * self.speed * follow_strength * speed_multiplier
            self.y += self.speed * speed_multiplier
            
            if dist < 80:
                evasion_strength = 1.2 - self.aggressiveness
                self.x += (dx / dist) * self.speed * -0.8 * evasion_strength
                
        else:
            self.x += self.direction_x * 1.1
            self.y += self.speed * 0.7
            
            if self.x < self.size or self.x > WIDTH - self.size:
                self.direction_x *= -1.2
        
    def draw(self, surface):
        scale = 1 + self.z / 500
        size = self.size * scale
        
        points = []
        if self.enemy_type == "follower":
            base_points = [
                (0, size),
                (-size//1.5, -size//3),
                (0, -size//2),
                (size//1.5, -size//3),
            ]
        else:
            base_points = [
                (0, size),
                (-size//2, -size//2),
                (size//2, -size//2),
            ]
        
        for px, py in base_points:
            screen_x = self.x + px
            screen_y = self.y + py
            points.append((screen_x, screen_y))
        
        pygame.draw.polygon(surface, self.color, points)
        
        border_color = YELLOW if self.enemy_type == "follower" else WHITE
        pygame.draw.polygon(surface, border_color, points, 2)
        
        center_x = self.x
        center_y = self.y - size * 0.2
        
        cabin_color = YELLOW if self.enemy_type == "follower" else CYAN
        pygame.draw.circle(surface, cabin_color, (int(center_x), int(center_y)), int(size/4))
        
        if self.enemy_type == "follower":
            aggro_indicator_size = int(size * 0.4 * self.aggressiveness)
            indicator_color = (255, int(255 * (1 - self.aggressiveness)), 0)
            pygame.draw.circle(surface, indicator_color, 
                             (int(center_x), int(center_y + size * 0.3)), 
                             aggro_indicator_size)

# Clases para fondos
class Star:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.z = random.randint(1, 500)
        self.size = random.randint(1, 3)
        self.speed = random.uniform(0.1, 0.5)
        self.color = (random.randint(200, 255), random.randint(200, 255), random.randint(200, 255))
        
    def update(self):
        self.z -= self.speed
        if self.z <= 0:
            self.x = random.randint(0, WIDTH)
            self.y = random.randint(0, HEIGHT)
            self.z = 500
            
    def draw(self, surface):
        scale = 1 - self.z / 500
        size = self.size * scale
        x = self.x * scale + (WIDTH / 2) * (1 - scale)
        y = self.y * scale + (HEIGHT / 2) * (1 - scale)
        pygame.draw.circle(surface, self.color, (int(x), int(y)), int(size))

class BackgroundTexture:
    def __init__(self):
        self.nebula_colors = [
            (50, 20, 80), (30, 10, 60), (80, 30, 100), 
            (20, 40, 80), (100, 20, 50)
        ]
        self.generate_texture()
        
    def generate_texture(self):
        self.texture = pygame.Surface((WIDTH, HEIGHT))
        self.texture.fill(BLACK)
        
        for _ in range(15):
            color = random.choice(self.nebula_colors)
            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)
            radius = random.randint(100, 300)
            
            temp_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(temp_surface, (*color, 30), (radius, radius), radius)
            self.texture.blit(temp_surface, (x - radius, y - radius), special_flags=pygame.BLEND_ALPHA_SDL2)
        
        for _ in range(20):
            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)
            radius = random.randint(2, 5)
            brightness = random.randint(200, 255)
            pygame.draw.circle(self.texture, (brightness, brightness, brightness), (x, y), radius)
            
        for _ in range(100):
            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)
            brightness = random.randint(50, 150)
            pygame.draw.circle(self.texture, (brightness, brightness, brightness), (x, y), 1)

class BackgroundPlanet:
    def __init__(self):
        self.x = random.randint(-100, WIDTH + 100)
        self.y = random.randint(-100, HEIGHT + 100)
        self.z = random.randint(300, 800)
        self.size = random.randint(40, 120)
        self.color = (
            random.randint(50, 200),
            random.randint(50, 200),
            random.randint(50, 200)
        )
        self.speed = random.uniform(0.1, 0.3)
        
    def update(self):
        self.z -= self.speed
        if self.z <= 0:
            self.reset()
            
    def reset(self):
        self.x = random.randint(-100, WIDTH + 100)
        self.y = random.randint(-100, HEIGHT + 100)
        self.z = 800
        self.size = random.randint(40, 120)
        
    def draw(self, surface):
        scale = max(0.1, 1 - self.z / 800)
        size = self.size * scale
        x = self.x * scale + (WIDTH / 2) * (1 - scale)
        y = self.y * scale + (HEIGHT / 2) * (1 - scale)
        
        if 0 <= x <= WIDTH and 0 <= y <= HEIGHT:
            pygame.draw.circle(surface, self.color, (int(x), int(y)), int(size))
            detail_color = (
                max(0, self.color[0] - 30),
                max(0, self.color[1] - 30),
                max(0, self.color[2] - 30)
            )
            pygame.draw.circle(surface, detail_color, 
                             (int(x - size * 0.3), int(y - size * 0.2)), 
                             int(size * 0.4))

# Función para mostrar HUD
def draw_hud(surface, player, enemies, level, movement_predictor):
    pygame.draw.rect(surface, (30, 30, 50, 180), (10, 10, 350, 160))
    pygame.draw.rect(surface, WHITE, (10, 10, 350, 160), 2)
    
    font = pygame.font.SysFont('Arial', 20)
    
    score_text = font.render(f"Score: {player.score}", True, WHITE)
    surface.blit(score_text, (20, 20))
    
    level_text = font.render(f"Level: {level}", True, WHITE)
    surface.blit(level_text, (20, 50))
    
    enemies_text = font.render(f"Enemies: {len(enemies)}", True, WHITE)
    surface.blit(enemies_text, (20, 80))
    
    enemies_to_level = max(0, 15 - player.enemies_defeated)
    level_progress_text = font.render(f"Next Level: {enemies_to_level}/15", True, YELLOW)
    surface.blit(level_progress_text, (20, 110))
    
    health_text = font.render("Health:", True, WHITE)
    surface.blit(health_text, (20, 140))
    
    pygame.draw.rect(surface, RED, (100, 140, 150, 15))
    pygame.draw.rect(surface, GREEN, (100, 140, player.health * 1.5, 15))
    pygame.draw.rect(surface, WHITE, (100, 140, 150, 15), 2)
    
    if movement_predictor and len(movement_predictor.player_positions) >= 10:
        pattern = movement_predictor.get_movement_pattern()
        pattern_text = font.render(f"Pattern: {pattern}", True, CYAN)
        surface.blit(pattern_text, (200, 20))
    
    difficulty_text = font.render(f"Difficulty: EXTREME", True, RED)
    surface.blit(difficulty_text, (WIDTH - 200, 140))
    
    instructions = [
        "CONTROLS:",
        "Arrow Keys - Move",
        "Q/E - Depth",
        "Space - Shoot",
        "RED = Smart Hunter"
    ]
    
    for i, line in enumerate(instructions):
        text = pygame.font.SysFont('Arial', 16).render(line, True, CYAN)
        surface.blit(text, (WIDTH - 180, 20 + i * 25))

# Función para pantalla de inicio
def draw_start_screen(surface, background, start_button, quit_button, mouse_pos, sound_manager):
    surface.blit(background.texture, (0, 0))
    
    title_font = pygame.font.SysFont('Arial', 80)
    title_text = title_font.render("SPACE DEFENDER", True, CYAN)
    surface.blit(title_text, (WIDTH//2 - title_text.get_width()//2, 150))
    
    subtitle_font = pygame.font.SysFont('Arial', 30)
    subtitle_text = subtitle_font.render("MODO EXTREMO - Alta Velocidad", True, RED)
    surface.blit(subtitle_text, (WIDTH//2 - subtitle_text.get_width()//2, 230))
    
    start_button.update(mouse_pos)
    quit_button.update(mouse_pos)
    start_button.draw(surface)
    quit_button.draw(surface)
    
    instructions = [
        "• Eliminate 15 enemies to level up",
        "• Red ships are AI hunters (FAST!)",
        "• Use Q/E for 3D movement",
        "• WARNING: Extreme enemy speed!",
        "• Many enemies spawn simultaneously"
    ]
    
    for i, line in enumerate(instructions):
        text = pygame.font.SysFont('Arial', 20).render(line, True, WHITE)
        surface.blit(text, (WIDTH//2 - text.get_width()//2, 400 + i * 40))

# Función principal del juego
def main():
    clock = pygame.time.Clock()
    
    # Inicializar sistema de sonido
    sound_manager = SoundManager()
    
    player = Player(sound_manager)
    enemies = []
    stars = [Star() for _ in range(100)]
    
    movement_predictor = MovementPredictor()
    background = BackgroundTexture()
    planets = [BackgroundPlanet() for _ in range(3)]
    
    start_button = Button(WIDTH//2 - 150, 500, 300, 60, "START GAME", GREEN, (100, 255, 100))
    quit_button = Button(WIDTH//2 - 150, 580, 300, 60, "QUIT", RED, (255, 100, 100))
    
    level = 1
    enemy_spawn_timer = 0
    enemy_spawn_delay = 600
    max_enemies_per_level = 12
    game_over = False
    game_started = False
    last_time = pygame.time.get_ticks()
    has_follower = False
    
    running = True
    while running:
        current_time = pygame.time.get_ticks()
        delta_time = current_time - last_time
        last_time = current_time
        
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    if game_started:
                        game_started = False
                        sound_manager.play_sound('select')
                if event.key == K_SPACE and game_started and not game_over:
                    player.shoot(current_time)
                if event.key == K_r and game_over:
                    # Reiniciar juego
                    player = Player(sound_manager)
                    enemies = []
                    level = 1
                    max_enemies_per_level = 10
                    enemy_spawn_delay = 600
                    game_over = False
                    has_follower = False
                    movement_predictor = MovementPredictor()
                    sound_manager.play_sound('select')
            elif event.type == MOUSEBUTTONDOWN:
                if not game_started:
                    if start_button.is_hovered(mouse_pos):
                        game_started = True
                        sound_manager.play_sound('select')
                    elif quit_button.is_hovered(mouse_pos):
                        sound_manager.play_sound('select')
                        running = False
        
        if not game_started:
            draw_start_screen(screen, background, start_button, quit_button, mouse_pos, sound_manager)
        elif not game_over:
            movement_predictor.update_player_position(player.x, player.y, current_time)
            
            keys = pygame.key.get_pressed()
            player.move(keys)
            player.update_bullets()
            
            for planet in planets:
                planet.update()
            
            enemy_spawn_timer += delta_time
            if enemy_spawn_timer >= enemy_spawn_delay and len(enemies) < max_enemies_per_level:
                enemies_to_spawn = random.randint(1, 3)
                
                for _ in range(enemies_to_spawn):
                    if len(enemies) < max_enemies_per_level:
                        if not has_follower and random.random() < 0.3 + (level * 0.08):
                            enemy_type = "follower"
                            has_follower = True
                        else:
                            enemy_type = "normal"
                        
                        enemies.append(Enemy(enemy_type, movement_predictor, level, sound_manager))
                
                enemy_spawn_timer = 0
            
            enemies_to_remove = []
            bullets_to_remove = []
            
            for enemy in enemies[:]:
                enemy.update(player, current_time)
                
                if enemy.y > HEIGHT + enemy.size:
                    enemies_to_remove.append(enemy)
                    if enemy.enemy_type == "follower":
                        has_follower = False
                    continue
                
                for bullet in player.bullets[:]:
                    dx = bullet.x - enemy.x
                    dy = bullet.y - enemy.y
                    dist = math.sqrt(dx*dx + dy*dy)
                    
                    if dist < enemy.size + bullet.size:
                        enemies_to_remove.append(enemy)
                        bullets_to_remove.append(bullet)
                        player.score += 10
                        player.enemies_defeated += 1
                        
                        sound_manager.play_sound('explosion')
                        
                        if enemy.enemy_type == "follower":
                            has_follower = False
                        break
                
                dx = player.x - enemy.x
                dy = player.y - enemy.y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < player.size + enemy.size:
                    player.health -= 15
                    enemies_to_remove.append(enemy)
                    
                    sound_manager.play_sound('hit')
                    
                    if enemy.enemy_type == "follower":
                        has_follower = False
                    
                    if player.health <= 0:
                        game_over = True
                        sound_manager.play_sound('game_over')
            
            for enemy in enemies_to_remove:
                if enemy in enemies:
                    enemies.remove(enemy)
            
            for bullet in bullets_to_remove:
                if bullet in player.bullets:
                    player.bullets.remove(bullet)
            
            for star in stars:
                star.update()
            
            if player.enemies_defeated >= 15:
                level += 1
                player.enemies_defeated = 0
                max_enemies_per_level = 15 + (level - 1) * 3
                enemy_spawn_delay = max(200, 600 - (level * 100))
                enemies.clear()
                has_follower = False
                
                sound_manager.play_sound('level_up')
                
                print(f"¡Nivel {level}! Enemigos máximos: {max_enemies_per_level}, Spawn delay: {enemy_spawn_delay}ms")
            
            screen.blit(background.texture, (0, 0))
            
            for planet in planets:
                planet.draw(screen)
            
            for star in stars:
                star.draw(screen)
            
            for enemy in enemies:
                enemy.draw(screen)
            
            # ESTA LÍNEA ESTABA CAUSANDO EL ERROR - AHORA CORREGIDA
            player.draw_bullets(screen)
            player.draw(screen)
            
            draw_hud(screen, player, enemies, level, movement_predictor)
            
        elif game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))
            
            font = pygame.font.SysFont('Arial', 50)
            game_over_text = font.render("GAME OVER", True, RED)
            screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 50))
            
            font = pygame.font.SysFont('Arial', 30)
            score_text = font.render(f"Final Score: {player.score}", True, WHITE)
            screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 + 20))
            
            level_text = font.render(f"Level Reached: {level}", True, YELLOW)
            screen.blit(level_text, (WIDTH//2 - level_text.get_width()//2, HEIGHT//2 + 60))
            
            restart_text = font.render("Press R to Restart", True, GREEN)
            screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 100))
            
            menu_text = font.render("Press ESC for Main Menu", True, CYAN)
            screen.blit(menu_text, (WIDTH//2 - menu_text.get_width()//2, HEIGHT//2 + 140))
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
    pygame.quit()