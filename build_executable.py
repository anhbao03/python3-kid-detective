"""
Build script for creating standalone executable
Supports Windows, macOS, and Linux
"""

import os
import sys
import subprocess
import platform
import shutil

def check_dependencies():
    """Check if required packages are installed"""
    print("Checking dependencies...")
    
    required_packages = {
        'PyInstaller': 'pyinstaller',
        'pygame': 'pygame',
        'opencv-python': 'cv2',
        'Pillow': 'PIL',
        'numpy': 'numpy'
    }
    
    missing = []
    for package_name, import_name in required_packages.items():
        try:
            __import__(import_name)
            print(f"  ✅ {package_name}")
        except ImportError:
            print(f"  ❌ {package_name} - NOT INSTALLED")
            missing.append(package_name)
    
    if missing:
        print("\n⚠️  Missing packages. Install with:")
        print(f"  pip install {' '.join(missing)}")
        return False
    
    print("\n✅ All dependencies installed!\n")
    return True


def clean_build_dirs():
    """Clean previous build directories"""
    print("Cleaning previous builds...")
    
    dirs_to_clean = ['build', 'dist', '__pycache__']
    files_to_clean = ['main.spec', 'EducationalGame.spec']
    
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"  Removed: {dir_name}/")
    
    for file_name in files_to_clean:
        if os.path.exists(file_name):
            os.remove(file_name)
            print(f"  Removed: {file_name}")
    
    print("✅ Clean complete\n")


def build_executable():
    """Build the executable using PyInstaller"""
    print("Building executable...\n")
    
    # Detect OS
    system = platform.system()
    
    # Build command
    cmd = [
        'pyinstaller',
        '--onefile',
        '--noconsole',
        '--name=EducationalGame',
    ]
    
    # Add data files
    separator = ';' if system == 'Windows' else ':'
    
    data_files = [
        f'config.json{separator}.',
        f'images{separator}images',
        f'sounds{separator}sounds',
    ]
    
    for data in data_files:
        cmd.extend(['--add-data', data])
    
    # Add hidden imports
    hidden_imports = [
        'pygame',
        'cv2',
        'numpy',
        'PIL',
        'PIL._tkinter_finder',
        'tensorflow',
        'tensorflow.keras',
    ]
    
    for module in hidden_imports:
        cmd.extend(['--hidden-import', module])
    
    # Add icon if exists
    if os.path.exists('icon.ico'):
        cmd.extend(['--icon', 'icon.ico'])
    
    # Add main script
    cmd.append('main.py')
    
    # Print command
    print("Running command:")
    print("  " + " ".join(cmd))
    print()
    
    # Run PyInstaller
    try:
        result = subprocess.run(cmd, check=True)
        return result.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Build failed with error: {e}")
        return False
    except FileNotFoundError:
        print("\n❌ PyInstaller not found. Install it with:")
        print("  pip install pyinstaller")
        return False


def verify_build():
    """Verify the build was successful"""
    print("\nVerifying build...")
    
    system = platform.system()
    exe_name = 'EducationalGame.exe' if system == 'Windows' else 'EducationalGame'
    exe_path = os.path.join('dist', exe_name)
    
    if os.path.exists(exe_path):
        size = os.path.getsize(exe_path) / (1024 * 1024)  # Convert to MB
        print(f"  ✅ Executable created: {exe_path}")
        print(f"  📦 Size: {size:.2f} MB")
        return True
    else:
        print(f"  ❌ Executable not found: {exe_path}")
        return False


def create_distribution_package():
    """Create a distribution package with all necessary files"""
    print("\nCreating distribution package...")
    
    dist_dir = 'EducationalGame_Package'
    
    # Create distribution directory
    if os.path.exists(dist_dir):
        shutil.rmtree(dist_dir)
    os.makedirs(dist_dir)
    
    # Copy executable
    system = platform.system()
    exe_name = 'EducationalGame.exe' if system == 'Windows' else 'EducationalGame'
    exe_src = os.path.join('dist', exe_name)
    
    if os.path.exists(exe_src):
        shutil.copy2(exe_src, dist_dir)
        print(f"  ✅ Copied: {exe_name}")
    
    # Copy data files
    files_to_copy = ['config.json', 'README.md', 'SETUP_INSTRUCTIONS.md']
    
    for file in files_to_copy:
        if os.path.exists(file):
            shutil.copy2(file, dist_dir)
            print(f"  ✅ Copied: {file}")
    
    # Copy directories
    dirs_to_copy = ['images', 'sounds']
    
    for dir_name in dirs_to_copy:
        if os.path.exists(dir_name):
            dest = os.path.join(dist_dir, dir_name)
            shutil.copytree(dir_name, dest)
            print(f"  ✅ Copied: {dir_name}/")
    
    print(f"\n✅ Distribution package created: {dist_dir}/")
    print(f"  You can now distribute the entire '{dist_dir}' folder")
    
    return True


def main():
    """Main build process"""
    print("=" * 60)
    print("Educational Game - Build Script")
    print("=" * 60)
    print()
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Build aborted due to missing dependencies")
        sys.exit(1)
    
    # Check if main.py exists
    if not os.path.exists('main.py'):
        print("❌ main.py not found in current directory")
        sys.exit(1)
    
    # Clean previous builds
    clean_build_dirs()
    
    # Build executable
    if not build_executable():
        print("\n❌ Build failed!")
        sys.exit(1)
    
    # Verify build
    if not verify_build():
        print("\n❌ Build verification failed!")
        sys.exit(1)
    
    # Create distribution package
    create_distribution_package()
    
    print("\n" + "=" * 60)
    print("🎉 BUILD SUCCESSFUL!")
    print("=" * 60)
    print("\nNext steps:")
    print("  1. Test the executable in dist/ folder")
    print("  2. Distribute the EducationalGame_Package/ folder")
    print("  3. Users can run the executable directly")
    print()


if __name__ == "__main__":
    main()
