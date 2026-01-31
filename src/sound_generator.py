import numpy as np

class SoundGenerator:
    def __init__(self):
        self.playing = set()
        self.sounds = {}
        try:
            import pygame
            pygame.mixer.init(frequency=44100, size=-16, channels=1)
            self.pygame = pygame
            self.create_notes()
        except:
            self.pygame = None

    def create_notes(self):
        note_frequencies = {
            "Do": 261.63,
            "Re": 293.66,
            "Mi": 329.63,
            "Fa": 349.23,
            "Sol": 392.00
        }
        
        for note_name, freq in note_frequencies.items():
            duration = 0.3
            sample_rate = 44100
            t = np.linspace(0, duration, int(sample_rate * duration), False)
            wave = np.sin(2 * np.pi * freq * t)
            
            envelope = np.ones_like(t)
            attack = int(0.01 * sample_rate)
            release = int(0.1 * sample_rate)
            envelope[:attack] = np.linspace(0, 1, attack)
            envelope[-release:] = np.linspace(1, 0, release)
            wave = wave * envelope
            
            wave = (wave * 32767).astype(np.int16)
            sound = self.pygame.sndarray.make_sound(wave)
            self.sounds[note_name] = sound

    def play_note(self, note_name):
        if self.pygame and note_name in self.sounds:
            if note_name not in self.playing:
                self.sounds[note_name].play()
                self.playing.add(note_name)

    def stop_note(self, note_name):
        if note_name in self.playing:
            self.playing.discard(note_name)

    def reset_playing(self):
        self.playing.clear()