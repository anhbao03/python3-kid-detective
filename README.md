# Educational Game with Camera Recognition

A child-friendly educational game application that supports both multiple-choice questions and camera-based object recognition.

## Features

### 1. Multiple Choice Mode
- Display one image per question
- Large, colorful answer buttons
- Immediate feedback with sound effects
- Progress tracking

### 2. Camera Recognition Mode
- Real-time camera preview
- Object recognition using AI
- Support for animals, fruits, and shapes
- Instant feedback on correct/incorrect recognition

### 3. Additional Features
- Child-friendly UI with bright colors and large buttons
- Progress indicator
- Score tracking
- "Open Canva" button (opens https://www.canva.com/)
- Restart functionality

## Installation

### Prerequisites
- Python 3.12 or higher
- Webcam (for camera recognition mode)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Create Required Directories

```bash
mkdir images sounds
```

### Step 3: Add Images and Sounds

#### Images Directory Structure
Place your question images in the `images/` directory:
```
images/
  ├── cat.jpg
  ├── dog.jpg
  ├── bird.jpg
  ├── apple.jpg
  ├── banana.jpg
  ├── orange.jpg
  ├── circle.png
  ├── square.png
  └── triangle.png
```

#### Sounds Directory Structure
Place audio files in the `sounds/` directory:
```
sounds/
  ├── correct.wav
  └── wrong.wav
```

**Note**: You can use any royalty-free sound effects or generate simple beep sounds.

### Step 4: Configure Questions

Edit `config.json` to customize your questions:

```json
{
  "questions": [
    {
      "type": "animals",
      "image": "images/cat.jpg",
      "answers": ["Cat", "Dog", "Bird"],
      "correct": "Cat"
    }
  ]
}
```

**Supported Types**: `animals`, `fruit`, `shape`

## Running the Application

### Run Directly with Python

```bash
python main.py
```

### Build Windows Executable

To create a standalone `.exe` file for Windows:

```bash
# Install PyInstaller
pip install pyinstaller

# Build the executable
pyinstaller --noconsole --onefile main.py

# The .exe will be in the dist/ folder
```

**For complete build with all dependencies:**

```bash
pyinstaller --noconsole --onefile --add-data "config.json;." --add-data "images;images" --add-data "sounds;sounds" main.py
```

## Usage Instructions

### Multiple Choice Mode (Default)
1. Look at the displayed image
2. Click on one of the answer buttons
3. Receive instant feedback (correct/incorrect)
4. Automatically moves to next question if correct

### Camera Recognition Mode
1. Click the "📷 Use Camera" button
2. Read the instruction (e.g., "Show me: Apple")
3. Hold the object in front of your webcam
4. Press **SPACEBAR** to capture and recognize
5. Receive instant feedback
6. If correct, automatically moves to next question
7. If incorrect, try again

### Controls
- **📷 Use Camera**: Toggle between multiple choice and camera mode
- **🎨 Open Canva**: Opens Canva.com in your browser
- **🔄 Restart**: Restart the game from the beginning
- **SPACEBAR**: Capture and recognize (in camera mode)

## Configuration

### config.json Structure

```json
{
  "questions": [
    {
      "type": "animals|fruit|shape",
      "image": "path/to/image.jpg",
      "answers": ["Option1", "Option2", "Option3"],
      "correct": "Option1"
    }
  ]
}
```

### Required Fields
- `type`: Category of the question (`animals`, `fruit`, or `shape`)
- `image`: Path to the question image
- `answers`: Array of possible answers (strings)
- `correct`: The correct answer (must match one from answers array)

## Camera Recognition Details

The application uses multiple recognition approaches:

1. **ML-Based Recognition** (Primary)
   - Uses MobileNetV2 pretrained model
   - Recognizes objects from ImageNet dataset
   - High accuracy for common objects

2. **Image Similarity** (Fallback)
   - Compares camera frame with reference images
   - Uses structural similarity
   - Works offline

### Recognition Categories

**Animals**: cat, dog, bird, fish, horse, cow, elephant, bear, zebra, giraffe, etc.

**Fruits**: banana, apple, orange, lemon, strawberry, pineapple, grape, watermelon, etc.

**Shapes**: circle, square, triangle, rectangle, oval, star, diamond, heart

## Troubleshooting

### Camera Not Working
- Ensure your webcam is connected and not in use by another application
- Check if OpenCV is installed: `pip install opencv-python`
- Try reinstalling opencv: `pip uninstall opencv-python && pip install opencv-python`

### Audio Not Working
- Ensure pygame is installed: `pip install pygame`
- Check if sound files exist in `sounds/` directory
- Verify sound files are in `.wav` format

### Image Not Loading
- Verify image path in `config.json` is correct
- Ensure images exist in the specified directory
- Check image file format (supported: jpg, png, jpeg, bmp)

### TensorFlow Issues
- If TensorFlow installation fails, the app will fall back to similarity matching
- For Windows, ensure you have Microsoft Visual C++ Redistributable installed
- Consider using TensorFlow CPU version: `pip install tensorflow-cpu`

## System Requirements

### Minimum Requirements
- OS: Windows 10, macOS 10.14+, or Linux
- RAM: 4GB
- Python: 3.8+
- Webcam: Any USB or built-in camera

### Recommended Requirements
- OS: Windows 11, macOS 12+, or Ubuntu 20.04+
- RAM: 8GB
- Python: 3.12
- Webcam: 720p or higher

## Credits

- Built with Python 3.12
- UI Framework: Tkinter
- Computer Vision: OpenCV
- Machine Learning: TensorFlow (MobileNetV2)
- Audio: Pygame

## License

This project is provided as-is for educational purposes.
