# Quick Setup Instructions

## Step-by-Step Installation Guide

### 1. Install Python Dependencies

Open a terminal/command prompt in the project directory and run:

```bash
pip install -r requirements.txt
```

**Note**: This will install:
- pygame (for audio)
- opencv-python (for camera)
- numpy (for image processing)
- Pillow (for image display)
- tensorflow (for AI recognition)

### 2. Prepare Image Files

Create image files for your questions in the `images/` folder:

#### Animals (examples):
- `images/cat.jpg` - Photo of a cat
- `images/dog.jpg` - Photo of a dog
- `images/bird.jpg` - Photo of a bird

#### Fruits (examples):
- `images/apple.jpg` - Photo of an apple
- `images/banana.jpg` - Photo of a banana
- `images/orange.jpg` - Photo of an orange

#### Shapes (examples):
- `images/circle.png` - Drawing of a circle
- `images/square.png` - Drawing of a square
- `images/triangle.png` - Drawing of a triangle

**Tips for Images**:
- Use clear, high-quality images
- Recommended size: 800x600 or larger
- Supported formats: JPG, PNG, JPEG, BMP
- Use bright, colorful images for children

### 3. Prepare Sound Files

Create or download sound effects for the `sounds/` folder:

- `sounds/correct.wav` - Success/correct answer sound
- `sounds/wrong.wav` - Error/incorrect answer sound

**Where to Get Sounds**:
- Create simple beep sounds using Audacity (free software)
- Download from free sound libraries:
  - https://freesound.org/
  - https://mixkit.co/free-sound-effects/
  - https://www.zapsplat.com/
- Use online sound generators
- Record your own sounds

**Sound Requirements**:
- Format: WAV (recommended)
- Duration: 0.5 - 2 seconds
- Child-friendly sounds (not scary)

### 4. Test the Application

Run the application to test:

```bash
python main.py
```

**First Run Checklist**:
- ✅ Window opens correctly
- ✅ Images display properly
- ✅ Sound effects play
- ✅ Answer buttons work
- ✅ Camera mode accessible (if you have a webcam)

### 5. Build Windows Executable (Optional)

To create a standalone `.exe` file:

```bash
# Install PyInstaller
pip install pyinstaller

# Build basic executable
pyinstaller --noconsole --onefile main.py
```

**For complete package with resources**:

```bash
pyinstaller --noconsole --onefile ^
  --add-data "config.json;." ^
  --add-data "images;images" ^
  --add-data "sounds;sounds" ^
  --icon=icon.ico ^
  --name "EducationalGame" ^
  main.py
```

**On macOS/Linux** (use `:` instead of `;`):

```bash
pyinstaller --noconsole --onefile \
  --add-data "config.json:." \
  --add-data "images:images" \
  --add-data "sounds:sounds" \
  --name "EducationalGame" \
  main.py
```

The executable will be in the `dist/` folder.

## Quick Testing Without Full Setup

If you want to test the application quickly without images and sounds:

1. The app will show warnings but still run
2. Multiple choice mode will show "Image not found" but buttons will work
3. Camera mode will be available if you have OpenCV installed
4. No audio will play without sound files

## Troubleshooting Common Issues

### Issue: "No module named pygame"
**Solution**: 
```bash
pip install pygame
```

### Issue: "No module named cv2"
**Solution**: 
```bash
pip install opencv-python
```

### Issue: "TensorFlow installation failed"
**Solution**: 
- The app will work without TensorFlow (uses image similarity instead)
- Or try: `pip install tensorflow-cpu` (smaller, CPU-only version)
- Or skip TensorFlow and use basic recognition

### Issue: Camera not detected
**Solution**:
- Check if webcam is connected
- Close other apps using the camera
- Try restarting the application
- Check camera permissions in system settings

### Issue: Images not showing
**Solution**:
- Verify image files exist in `images/` folder
- Check file names match exactly what's in `config.json`
- Ensure image formats are supported (jpg, png)
- Check file paths (use forward slashes: `images/cat.jpg`)

### Issue: PyInstaller build fails
**Solution**:
```bash
# Try updating PyInstaller
pip install --upgrade pyinstaller

# Use simpler build command
pyinstaller --onefile main.py
```

## Minimum Working Setup

To get started with minimal setup:

1. **Install only core dependencies**:
```bash
pip install pygame Pillow
```

2. **Create one test question**:
   - Add one image: `images/test.jpg`
   - Edit config.json with just one question
   - Add simple sound files

3. **Run and test**:
```bash
python main.py
```

## Creating Simple Sound Files with Python

If you don't have sound files, create simple beeps using this script:

```python
import numpy as np
import wave

def create_beep(filename, frequency=440, duration=0.5, sample_rate=44100):
    """Create a simple beep sound"""
    t = np.linspace(0, duration, int(sample_rate * duration))
    audio = np.sin(2 * np.pi * frequency * t)
    audio = (audio * 32767).astype(np.int16)
    
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(audio.tobytes())

# Create sound files
create_beep('sounds/correct.wav', frequency=800, duration=0.3)  # High pitch for correct
create_beep('sounds/wrong.wav', frequency=300, duration=0.5)    # Low pitch for wrong
```

Save as `create_sounds.py` and run:
```bash
python create_sounds.py
```

## Next Steps

After successful installation:

1. **Customize Questions**: Edit `config.json` with your own questions
2. **Add More Images**: Expand your image library
3. **Test Camera Mode**: Try camera recognition with real objects
4. **Customize UI**: Modify colors and text in `main.py`
5. **Build Executable**: Create standalone app for distribution

## Support

For issues or questions:
- Check the main README.md for detailed documentation
- Review the troubleshooting section above
- Ensure all dependencies are installed correctly
- Verify Python version (3.8+ required, 3.12 recommended)
