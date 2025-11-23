"""
Test script to verify the educational game installation
Checks all dependencies and files
"""

import os
import sys
import json

def print_header(text):
    """Print a formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)


def check_python_version():
    """Check Python version"""
    print_header("Python Version")
    
    version = sys.version_info
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    print(f"Python Version: {version_str}")
    
    if version.major == 3 and version.minor >= 8:
        print("✅ Python version is compatible")
        return True
    else:
        print("❌ Python 3.8+ required")
        return False


def check_dependencies():
    """Check if required packages are installed"""
    print_header("Dependencies Check")
    
    packages = {
        'Core Dependencies': {
            'tkinter': 'tkinter',
            'Pillow': 'PIL',
            'numpy': 'numpy',
        },
        'Audio Support': {
            'pygame': 'pygame',
        },
        'Camera Support': {
            'opencv-python': 'cv2',
        },
        'AI Recognition (Optional)': {
            'tensorflow': 'tensorflow',
        }
    }
    
    all_good = True
    
    for category, deps in packages.items():
        print(f"\n{category}:")
        for package_name, import_name in deps.items():
            try:
                module = __import__(import_name)
                version = getattr(module, '__version__', 'unknown')
                print(f"  ✅ {package_name:20} - v{version}")
            except ImportError:
                print(f"  ❌ {package_name:20} - NOT INSTALLED")
                if category != 'AI Recognition (Optional)':
                    all_good = False
    
    return all_good


def check_file_structure():
    """Check if all required files and directories exist"""
    print_header("File Structure Check")
    
    required_files = [
        'main.py',
        'config.json',
        'README.md',
        'requirements.txt',
    ]
    
    required_dirs = [
        'images',
        'sounds',
    ]
    
    all_good = True
    
    print("\nRequired Files:")
    for file in required_files:
        if os.path.exists(file):
            size = os.path.getsize(file)
            print(f"  ✅ {file:30} ({size:,} bytes)")
        else:
            print(f"  ❌ {file:30} - NOT FOUND")
            all_good = False
    
    print("\nRequired Directories:")
    for dir in required_dirs:
        if os.path.exists(dir) and os.path.isdir(dir):
            count = len(os.listdir(dir))
            print(f"  ✅ {dir:30} ({count} files)")
        else:
            print(f"  ❌ {dir:30} - NOT FOUND")
            all_good = False
    
    return all_good


def check_config_file():
    """Validate config.json"""
    print_header("Config File Validation")
    
    if not os.path.exists('config.json'):
        print("❌ config.json not found")
        return False
    
    try:
        with open('config.json', 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        print("✅ config.json is valid JSON")
        
        # Check structure
        if 'questions' not in config:
            print("❌ config.json missing 'questions' array")
            return False
        
        questions = config['questions']
        print(f"✅ Found {len(questions)} questions")
        
        # Validate each question
        supported_types = ['animals', 'fruit', 'shape']
        issues = []
        
        for idx, q in enumerate(questions):
            q_num = idx + 1
            
            # Check required fields
            if 'type' not in q:
                issues.append(f"Question {q_num}: missing 'type'")
            elif q['type'] not in supported_types:
                issues.append(f"Question {q_num}: invalid type '{q['type']}'")
            
            if 'image' not in q:
                issues.append(f"Question {q_num}: missing 'image'")
            elif not os.path.exists(q['image']):
                issues.append(f"Question {q_num}: image not found '{q['image']}'")
            
            if 'answers' not in q:
                issues.append(f"Question {q_num}: missing 'answers'")
            elif not isinstance(q['answers'], list):
                issues.append(f"Question {q_num}: 'answers' must be an array")
            
            if 'correct' not in q:
                issues.append(f"Question {q_num}: missing 'correct'")
            elif 'answers' in q and q['correct'] not in q['answers']:
                issues.append(f"Question {q_num}: 'correct' not in 'answers'")
        
        if issues:
            print(f"\n⚠️  Found {len(issues)} issues:")
            for issue in issues[:10]:  # Show first 10
                print(f"  - {issue}")
            if len(issues) > 10:
                print(f"  ... and {len(issues) - 10} more")
            return False
        else:
            print("✅ All questions are valid")
            return True
        
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON: {e}")
        return False
    except Exception as e:
        print(f"❌ Error reading config: {e}")
        return False


def check_images():
    """Check image files"""
    print_header("Image Files Check")
    
    if not os.path.exists('images'):
        print("❌ images/ directory not found")
        return False
    
    images = [f for f in os.listdir('images') if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]
    
    if not images:
        print("⚠️  No image files found in images/ directory")
        print("   Run: python create_example_assets.py")
        return False
    
    print(f"✅ Found {len(images)} image files:")
    for img in sorted(images)[:10]:  # Show first 10
        path = os.path.join('images', img)
        size = os.path.getsize(path)
        print(f"  - {img:30} ({size:,} bytes)")
    
    if len(images) > 10:
        print(f"  ... and {len(images) - 10} more")
    
    return True


def check_sounds():
    """Check sound files"""
    print_header("Sound Files Check")
    
    if not os.path.exists('sounds'):
        print("❌ sounds/ directory not found")
        return False
    
    required_sounds = ['correct.wav', 'wrong.wav']
    all_good = True
    
    for sound in required_sounds:
        path = os.path.join('sounds', sound)
        if os.path.exists(path):
            size = os.path.getsize(path)
            print(f"  ✅ {sound:20} ({size:,} bytes)")
        else:
            print(f"  ❌ {sound:20} - NOT FOUND")
            all_good = False
    
    if not all_good:
        print("\n⚠️  Missing sound files")
        print("   Run: python create_example_assets.py")
    
    return all_good


def check_camera():
    """Check if camera is available"""
    print_header("Camera Check")
    
    try:
        import cv2
        
        camera = cv2.VideoCapture(0)
        if camera.isOpened():
            ret, frame = camera.read()
            camera.release()
            
            if ret:
                print("✅ Camera is working")
                print(f"   Resolution: {frame.shape[1]}x{frame.shape[0]}")
                return True
            else:
                print("⚠️  Camera opened but failed to capture frame")
                return False
        else:
            print("⚠️  Camera not available or in use")
            print("   Camera recognition mode will be disabled")
            return False
    
    except ImportError:
        print("⚠️  OpenCV not installed")
        print("   Camera recognition will be unavailable")
        return False
    except Exception as e:
        print(f"⚠️  Camera check failed: {e}")
        return False


def print_summary(results):
    """Print test summary"""
    print_header("Test Summary")
    
    categories = {
        'Python Version': results['python'],
        'Dependencies': results['dependencies'],
        'File Structure': results['files'],
        'Config File': results['config'],
        'Image Files': results['images'],
        'Sound Files': results['sounds'],
        'Camera': results['camera'],
    }
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for category, status in categories.items():
        icon = "✅" if status else "❌"
        print(f"  {icon} {category}")
    
    print()
    print(f"Result: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n🎉 All checks passed! You're ready to run the game!")
        print("\nRun the game with:")
        print("  python main.py")
    elif results['python'] and results['dependencies'] and results['config']:
        print("\n⚠️  Some optional checks failed, but the game should work")
        print("\nRun the game with:")
        print("  python main.py")
    else:
        print("\n❌ Critical checks failed. Please fix the issues above.")
        print("\nQuick fixes:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Create assets: python create_example_assets.py")
        print("  3. Check config.json for errors")


def main():
    """Run all tests"""
    print("=" * 60)
    print("  Educational Game - Installation Test")
    print("=" * 60)
    
    results = {
        'python': check_python_version(),
        'dependencies': check_dependencies(),
        'files': check_file_structure(),
        'config': check_config_file(),
        'images': check_images(),
        'sounds': check_sounds(),
        'camera': check_camera(),
    }
    
    print_summary(results)


if __name__ == "__main__":
    main()
