# Quick Start Guide

Get the Educational Game running in 5 minutes!

## 🚀 Fast Setup (Recommended)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Create Example Assets
```bash
python create_example_assets.py
```

This will create:
- Example shape images (circle, square, triangle)
- Placeholder images for animals and fruits
- Sound effects (correct/wrong)

### Step 3: Run the Game
```bash
python main.py
```

That's it! The game should now be running.

---

## 📋 Complete Setup

### 1. Install Python
- Download Python 3.12 from https://www.python.org/
- During installation, check "Add Python to PATH"

### 2. Install Dependencies
Open terminal/command prompt in the project folder:

```bash
pip install -r requirements.txt
```

**Note**: TensorFlow might take a while to install. If it fails, the game will still work with basic recognition.

### 3. Test Installation
```bash
python test_installation.py
```

This will check:
- ✅ Python version
- ✅ All dependencies
- ✅ File structure
- ✅ Config validation
- ✅ Image and sound files
- ✅ Camera availability

### 4. Create Assets
```bash
python create_example_assets.py
```

**OR** manually add your own:
- Add images to `images/` folder
- Add sounds to `sounds/` folder
- Update `config.json` with your questions

### 5. Run the Game
```bash
python main.py
```

---

## 🎮 How to Play

### Multiple Choice Mode (Default)
1. Look at the image
2. Click the correct answer
3. Get instant feedback
4. Move to next question

### Camera Recognition Mode
1. Click "📷 Use Camera"
2. Read the instruction (e.g., "Show me: Apple")
3. Hold object in front of camera
4. Press **SPACEBAR** to capture
5. Get instant feedback
6. If correct, move to next question

### Controls
- **Camera Button**: Switch between quiz and camera mode
- **Canva Button**: Open Canva.com for creating custom images
- **Restart Button**: Start the game over
- **Spacebar**: Capture image (in camera mode)

---

## 🔧 Customization

### Add Your Own Questions

Edit `config.json`:

```json
{
  "questions": [
    {
      "type": "animals",
      "image": "images/elephant.jpg",
      "answers": ["Elephant", "Rhino", "Hippo"],
      "correct": "Elephant"
    }
  ]
}
```

**Question Types**:
- `animals` - for animal recognition
- `fruit` - for fruit recognition  
- `shape` - for shape recognition

### Add Your Own Images

1. Create/download images
2. Save to `images/` folder
3. Update `config.json` with the file path
4. Use clear, high-quality images

**Recommended**:
- Size: 800x600 or larger
- Format: JPG or PNG
- Bright, colorful images
- Clear subject

### Change Sounds

Replace files in `sounds/` folder:
- `correct.wav` - success sound
- `wrong.wav` - error sound

**Requirements**:
- Format: WAV (recommended)
- Duration: 0.5 - 2 seconds
- Child-friendly sounds

---

## 📦 Building Executable

To create a standalone `.exe` file:

```bash
python build_executable.py
```

This will:
1. Check all dependencies
2. Build the executable
3. Create a distribution package
4. Package all assets together

The executable will be in `EducationalGame_Package/` folder.

**Manual build**:
```bash
pip install pyinstaller
pyinstaller --noconsole --onefile main.py
```

---

## ❓ Troubleshooting

### Game won't start
```bash
# Test your installation
python test_installation.py

# Check for missing dependencies
pip install -r requirements.txt
```

### No images showing
```bash
# Create example images
python create_example_assets.py

# Or check your config.json paths
```

### No sound
```bash
# Create example sounds
python create_example_assets.py

# Or check sounds/ folder exists
```

### Camera not working
- Close other apps using the camera
- Check camera permissions
- Restart the application
- Camera mode will be disabled if no camera found

### TensorFlow won't install
```bash
# Try CPU version
pip install tensorflow-cpu

# Or skip it - game works without TensorFlow
# It will use basic image matching instead
```

---

## 🎯 Tips for Best Experience

### For Parents/Teachers
1. Use **real photos** for better recognition
2. Start with **multiple choice** mode for younger children
3. Use **camera mode** for interactive learning
4. Customize questions to match learning goals
5. Keep questions simple and clear

### For Better Camera Recognition
1. Use **good lighting**
2. Hold object **steady** in front of camera
3. Fill the frame with the object
4. Use objects similar to training images
5. Avoid cluttered backgrounds

### Image Tips
1. Use bright, colorful images
2. Single object per image
3. Clear, simple backgrounds
4. High resolution (800x600+)
5. Real photos work better than drawings

---

## 📞 Support

### Check These First
1. ✅ Python 3.8+ installed
2. ✅ All dependencies installed
3. ✅ `images/` and `sounds/` folders exist
4. ✅ `config.json` is valid

### Common Commands
```bash
# Test everything
python test_installation.py

# Create example assets
python create_example_assets.py

# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py

# Build executable
python build_executable.py
```

---

## 🌟 Next Steps

1. ✅ Test with example assets
2. 🖼️ Replace with real images
3. 🎵 Add custom sounds (optional)
4. 📝 Customize questions in config.json
5. 🎮 Test camera recognition
6. 📦 Build executable for distribution
7. 🚀 Share with children!

---

**Ready to start?**

```bash
python main.py
```

Enjoy! 🎉
