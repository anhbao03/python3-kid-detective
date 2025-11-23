"""
Helper script to create example images and sound files for the educational game
Run this script to quickly set up placeholder assets for testing
"""

import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import wave

def create_shape_image(shape_name, filename, size=(800, 600), color=(52, 152, 219)):
    """Create a simple shape image"""
    img = Image.new('RGB', size, 'white')
    draw = ImageDraw.Draw(img)
    
    center_x, center_y = size[0] // 2, size[1] // 2
    shape_size = min(size) // 3
    
    if shape_name == 'circle':
        # Draw circle
        bbox = [
            center_x - shape_size,
            center_y - shape_size,
            center_x + shape_size,
            center_y + shape_size
        ]
        draw.ellipse(bbox, fill=color, outline='black', width=5)
    
    elif shape_name == 'square':
        # Draw square
        bbox = [
            center_x - shape_size,
            center_y - shape_size,
            center_x + shape_size,
            center_y + shape_size
        ]
        draw.rectangle(bbox, fill=color, outline='black', width=5)
    
    elif shape_name == 'triangle':
        # Draw triangle
        points = [
            (center_x, center_y - shape_size),  # Top
            (center_x - shape_size, center_y + shape_size),  # Bottom left
            (center_x + shape_size, center_y + shape_size)   # Bottom right
        ]
        draw.polygon(points, fill=color, outline='black', width=5)
    
    # Add label
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
    except:
        font = ImageFont.load_default()
    
    text = shape_name.upper()
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    text_x = (size[0] - text_width) // 2
    text_y = size[1] - 100
    
    draw.text((text_x, text_y), text, fill='black', font=font)
    
    img.save(filename)
    print(f"Created: {filename}")


def create_placeholder_image(category, item_name, filename, size=(800, 600)):
    """Create a placeholder image with text"""
    # Colors for different categories
    colors = {
        'animals': (255, 200, 87),   # Yellow
        'fruit': (255, 107, 107),     # Red
        'shape': (52, 152, 219)       # Blue
    }
    
    bg_color = colors.get(category, (200, 200, 200))
    
    img = Image.new('RGB', size, bg_color)
    draw = ImageDraw.Draw(img)
    
    # Draw border
    draw.rectangle([10, 10, size[0]-10, size[1]-10], outline='black', width=8)
    
    # Draw emoji/icon area
    center_x, center_y = size[0] // 2, size[1] // 2
    emoji_size = min(size) // 4
    
    # Simple icon representation
    icon_bbox = [
        center_x - emoji_size,
        center_y - emoji_size - 50,
        center_x + emoji_size,
        center_y + emoji_size - 50
    ]
    draw.ellipse(icon_bbox, fill='white', outline='black', width=5)
    
    # Add text
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 64)
    except:
        font = ImageFont.load_default()
    
    text = item_name.upper()
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    text_x = (size[0] - text_width) // 2
    text_y = center_y + emoji_size + 30
    
    # Draw text shadow
    draw.text((text_x + 3, text_y + 3), text, fill='gray', font=font)
    # Draw text
    draw.text((text_x, text_y), text, fill='black', font=font)
    
    # Add category label
    try:
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
    except:
        small_font = font
    
    category_text = f"({category})"
    bbox = draw.textbbox((0, 0), category_text, font=small_font)
    cat_width = bbox[2] - bbox[0]
    draw.text(((size[0] - cat_width) // 2, 30), category_text, fill='darkblue', font=small_font)
    
    img.save(filename)
    print(f"Created: {filename}")


def create_beep(filename, frequency=440, duration=0.5, sample_rate=44100):
    """Create a simple beep sound"""
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    
    # Generate sine wave
    audio = np.sin(2 * np.pi * frequency * t)
    
    # Apply envelope to avoid clicks
    envelope = np.ones_like(audio)
    fade_samples = int(0.01 * sample_rate)  # 10ms fade
    envelope[:fade_samples] = np.linspace(0, 1, fade_samples)
    envelope[-fade_samples:] = np.linspace(1, 0, fade_samples)
    audio = audio * envelope
    
    # Convert to 16-bit integer
    audio = (audio * 32767).astype(np.int16)
    
    # Write WAV file
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 2 bytes (16-bit)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(audio.tobytes())
    
    print(f"Created: {filename}")


def create_multi_tone_sound(filename, frequencies, duration=0.5, sample_rate=44100):
    """Create a sound with multiple tones"""
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    
    audio = np.zeros_like(t)
    for freq in frequencies:
        audio += np.sin(2 * np.pi * freq * t)
    
    # Normalize
    audio = audio / len(frequencies)
    
    # Apply envelope
    envelope = np.ones_like(audio)
    fade_samples = int(0.01 * sample_rate)
    envelope[:fade_samples] = np.linspace(0, 1, fade_samples)
    envelope[-fade_samples:] = np.linspace(1, 0, fade_samples)
    audio = audio * envelope
    
    # Convert to 16-bit integer
    audio = (audio * 32767 * 0.8).astype(np.int16)
    
    # Write WAV file
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(audio.tobytes())
    
    print(f"Created: {filename}")


def main():
    """Create all example assets"""
    print("Creating example assets for Educational Game...\n")
    
    # Create directories if they don't exist
    os.makedirs('images', exist_ok=True)
    os.makedirs('sounds', exist_ok=True)
    
    print("Creating shape images...")
    # Create shape images
    create_shape_image('circle', 'images/circle.png', color=(52, 152, 219))
    create_shape_image('square', 'images/square.png', color=(46, 204, 113))
    create_shape_image('triangle', 'images/triangle.png', color=(155, 89, 182))
    
    print("\nCreating animal placeholder images...")
    # Create animal placeholders
    create_placeholder_image('animals', 'Cat', 'images/cat.jpg')
    create_placeholder_image('animals', 'Dog', 'images/dog.jpg')
    create_placeholder_image('animals', 'Bird', 'images/bird.jpg')
    
    print("\nCreating fruit placeholder images...")
    # Create fruit placeholders
    create_placeholder_image('fruit', 'Apple', 'images/apple.jpg')
    create_placeholder_image('fruit', 'Banana', 'images/banana.jpg')
    create_placeholder_image('fruit', 'Orange', 'images/orange.jpg')
    
    print("\nCreating sound effects...")
    # Create sound effects
    # Correct sound - happy ascending tones
    create_multi_tone_sound('sounds/correct.wav', [523, 659, 784], duration=0.4)
    
    # Wrong sound - descending tone
    create_beep('sounds/wrong.wav', frequency=200, duration=0.5)
    
    print("\n✅ All example assets created successfully!")
    print("\nYou can now run the application:")
    print("  python main.py")
    print("\nNote: Replace placeholder images with real photos for better experience.")


if __name__ == "__main__":
    main()
