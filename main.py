"""
Educational Game Application with Camera Recognition
Supports multiple choice and camera-based object recognition
"""

import tkinter as tk
from tkinter import messagebox, ttk
import json
import os
import sys
import webbrowser
from pathlib import Path
import random
from typing import List, Dict, Optional
import threading
import time

# Import for audio
try:
    import pygame
    pygame.mixer.init()
    AUDIO_AVAILABLE = True
except ImportError:
    AUDIO_AVAILABLE = False
    print("Warning: pygame not available. Audio will be disabled.")

# Import for image processing
try:
    import cv2
    import numpy as np
    from PIL import Image, ImageTk
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False
    print("Warning: OpenCV not available. Camera recognition will be disabled.")

# Import for ML-based recognition
try:
    from tensorflow.keras.applications import MobileNetV2
    from tensorflow.keras.applications.mobilenet_v2 import preprocess_input, decode_predictions
    from tensorflow.keras.preprocessing import image as keras_image
    ML_AVAILABLE = True
except ImportError:
    ML_AVAILABLE = False
    print("Warning: TensorFlow not available. Using basic image matching.")


class ImageRecognizer:
    """Handles image recognition using multiple approaches"""
    
    def __init__(self):
        self.model = None
        self.reference_images = {}
        
        # Category mappings for MobileNetV2 ImageNet labels
        self.category_mappings = {
            'animals': [
                'cat', 'dog', 'bird', 'fish', 'horse', 'cow', 'elephant', 
                'bear', 'zebra', 'giraffe', 'tiger', 'lion', 'monkey',
                'rabbit', 'duck', 'chicken', 'pig', 'sheep', 'goat'
            ],
            'fruit': [
                'banana', 'apple', 'orange', 'lemon', 'strawberry', 
                'pineapple', 'grape', 'watermelon', 'pomegranate'
            ],
            'shape': [
                'circle', 'square', 'triangle', 'rectangle', 'oval',
                'star', 'diamond', 'heart'
            ]
        }
        
        if ML_AVAILABLE:
            try:
                self.model = MobileNetV2(weights='imagenet')
                print("MobileNetV2 model loaded successfully")
            except Exception as e:
                print(f"Failed to load MobileNetV2: {e}")
                self.model = None
    
    def load_reference_image(self, category: str, image_path: str):
        """Load reference image for similarity comparison"""
        if not CV2_AVAILABLE:
            return
        
        try:
            img = cv2.imread(image_path)
            if img is not None:
                # Resize and convert to grayscale for comparison
                img = cv2.resize(img, (224, 224))
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                self.reference_images[category] = gray
        except Exception as e:
            print(f"Error loading reference image {image_path}: {e}")
    
    def recognize_with_ml(self, frame) -> Optional[str]:
        """Recognize object using MobileNetV2"""
        if not ML_AVAILABLE or self.model is None:
            return None
        
        try:
            # Resize frame to 224x224
            img = cv2.resize(frame, (224, 224))
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            
            # Preprocess for MobileNetV2
            img_array = np.expand_dims(img, axis=0)
            img_array = preprocess_input(img_array)
            
            # Predict
            predictions = self.model.predict(img_array, verbose=0)
            decoded = decode_predictions(predictions, top=5)[0]
            
            # Return top prediction label
            for _, label, score in decoded:
                if score > 0.1:  # Confidence threshold
                    return label.lower()
            
            return None
        except Exception as e:
            print(f"ML recognition error: {e}")
            return None
    
    def recognize_with_similarity(self, frame, target_category: str) -> float:
        """Recognize object using image similarity"""
        if not CV2_AVAILABLE or target_category not in self.reference_images:
            return 0.0
        
        try:
            # Resize and convert to grayscale
            frame_resized = cv2.resize(frame, (224, 224))
            gray = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2GRAY)
            
            # Compare with reference image
            reference = self.reference_images[target_category]
            
            # Calculate structural similarity
            difference = cv2.absdiff(reference, gray)
            similarity = 1.0 - (np.mean(difference) / 255.0)
            
            return similarity
        except Exception as e:
            print(f"Similarity recognition error: {e}")
            return 0.0
    
    def recognize(self, frame, expected_answer: str, question_type: str) -> bool:
        """
        Main recognition method
        Returns True if the object matches the expected answer
        """
        if not CV2_AVAILABLE:
            return False
        
        expected_answer_lower = expected_answer.lower()
        
        # Try ML-based recognition first
        if ML_AVAILABLE and self.model is not None:
            detected_label = self.recognize_with_ml(frame)
            if detected_label:
                print(f"ML detected: {detected_label}")
                
                # Check if detected label matches expected answer
                if expected_answer_lower in detected_label or detected_label in expected_answer_lower:
                    return True
                
                # Check if detected label is in the same category
                if question_type in self.category_mappings:
                    category_keywords = self.category_mappings[question_type]
                    for keyword in category_keywords:
                        if keyword in detected_label and keyword in expected_answer_lower:
                            return True
        
        # Fall back to similarity comparison
        similarity = self.recognize_with_similarity(frame, question_type)
        print(f"Similarity score: {similarity:.2f}")
        
        # Threshold for similarity match
        return similarity > 0.4


class GameManager:
    """Manages game state, questions, and modes"""
    
    def __init__(self, config_path: str = "config.json"):
        self.config_path = config_path
        self.questions: List[Dict] = []
        self.current_question_index = 0
        self.score = 0
        self.mode = "multiple_choice"  # or "camera"
        self.recognizer = ImageRecognizer()
        
        self.load_config()
    
    def load_config(self):
        """Load and validate config.json"""
        try:
            if not os.path.exists(self.config_path):
                raise FileNotFoundError(f"Config file not found: {self.config_path}")
            
            with open(self.config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            if 'questions' not in config:
                raise ValueError("Config must contain 'questions' array")
            
            self.questions = []
            supported_types = ['animals', 'fruit', 'shape']
            
            for idx, q in enumerate(config['questions']):
                # Validate required fields
                if 'type' not in q:
                    raise ValueError(f"Question {idx} missing 'type' field")
                if 'image' not in q:
                    raise ValueError(f"Question {idx} missing 'image' field")
                if 'answers' not in q:
                    raise ValueError(f"Question {idx} missing 'answers' field")
                if 'correct' not in q:
                    raise ValueError(f"Question {idx} missing 'correct' field")
                
                # Validate type
                if q['type'] not in supported_types:
                    raise ValueError(f"Question {idx} has unsupported type: {q['type']}")
                
                # Validate image exists
                if not os.path.exists(q['image']):
                    print(f"Warning: Image not found: {q['image']}")
                else:
                    # Load reference image for recognition
                    self.recognizer.load_reference_image(q['type'], q['image'])
                
                self.questions.append(q)
            
            if not self.questions:
                raise ValueError("No valid questions found in config")
            
            print(f"Loaded {len(self.questions)} questions successfully")
            
        except Exception as e:
            messagebox.showerror("Config Error", f"Failed to load config.json:\n{str(e)}")
            sys.exit(1)
    
    def get_current_question(self) -> Optional[Dict]:
        """Get current question"""
        if 0 <= self.current_question_index < len(self.questions):
            return self.questions[self.current_question_index]
        return None
    
    def next_question(self):
        """Move to next question"""
        self.current_question_index += 1
    
    def is_finished(self) -> bool:
        """Check if all questions are answered"""
        return self.current_question_index >= len(self.questions)
    
    def check_answer(self, selected_answer: str) -> bool:
        """Check if answer is correct"""
        question = self.get_current_question()
        if question:
            is_correct = selected_answer == question['correct']
            if is_correct:
                self.score += 1
            return is_correct
        return False
    
    def restart(self):
        """Restart the game"""
        self.current_question_index = 0
        self.score = 0
        self.mode = "multiple_choice"
    
    def get_progress(self) -> str:
        """Get progress string"""
        return f"Question {self.current_question_index + 1} / {len(self.questions)}"
    
    def get_score(self) -> str:
        """Get score string"""
        return f"Score: {self.score} / {len(self.questions)}"


class GameUI:
    """Main UI for the educational game"""
    
    def __init__(self, root: tk.Tk, game_manager: GameManager):
        self.root = root
        self.game = game_manager
        self.camera = None
        self.camera_active = False
        self.camera_thread = None
        self.camera_stop = False
        self.current_frame = None
        
        self.setup_window()
        self.create_widgets()
        self.show_question()
    
    def setup_window(self):
        """Setup main window"""
        self.root.title("Educational Game")
        self.root.geometry("900x700")
        self.root.configure(bg="#FFE5B4")  # Peach color
        
        # Center window
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """Create all UI widgets"""
        # Header frame
        header_frame = tk.Frame(self.root, bg="#FFE5B4")
        header_frame.pack(pady=20)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="🎓 Learning Game 🎓",
            font=("Arial", 32, "bold"),
            bg="#FFE5B4",
            fg="#FF6B6B"
        )
        title_label.pack()
        
        # Progress
        self.progress_label = tk.Label(
            header_frame,
            text="",
            font=("Arial", 16),
            bg="#FFE5B4",
            fg="#4ECDC4"
        )
        self.progress_label.pack(pady=5)
        
        # Image/Camera display area
        self.display_frame = tk.Frame(self.root, bg="white", relief=tk.RIDGE, borderwidth=3)
        self.display_frame.pack(pady=20, padx=50)
        
        self.image_label = tk.Label(self.display_frame, bg="white")
        self.image_label.pack(padx=20, pady=20)
        
        # Question instruction (for camera mode)
        self.instruction_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 24, "bold"),
            bg="#FFE5B4",
            fg="#FF6B6B"
        )
        self.instruction_label.pack(pady=10)
        
        # Answers frame
        self.answers_frame = tk.Frame(self.root, bg="#FFE5B4")
        self.answers_frame.pack(pady=20)
        
        # Mode switch buttons
        buttons_frame = tk.Frame(self.root, bg="#FFE5B4")
        buttons_frame.pack(pady=10)
        
        self.camera_button = tk.Button(
            buttons_frame,
            text="📷 Use Camera",
            font=("Arial", 14, "bold"),
            bg="#4ECDC4",
            fg="white",
            padx=20,
            pady=10,
            command=self.toggle_camera_mode,
            cursor="hand2"
        )
        self.camera_button.pack(side=tk.LEFT, padx=10)
        
        if not CV2_AVAILABLE:
            self.camera_button.config(state=tk.DISABLED, text="📷 Camera Unavailable")
        
        canva_button = tk.Button(
            buttons_frame,
            text="🎨 Open Canva",
            font=("Arial", 14, "bold"),
            bg="#9B59B6",
            fg="white",
            padx=20,
            pady=10,
            command=self.open_canva,
            cursor="hand2"
        )
        canva_button.pack(side=tk.LEFT, padx=10)
        
        restart_button = tk.Button(
            buttons_frame,
            text="🔄 Restart",
            font=("Arial", 14, "bold"),
            bg="#FF6B6B",
            fg="white",
            padx=20,
            pady=10,
            command=self.restart_game,
            cursor="hand2"
        )
        restart_button.pack(side=tk.LEFT, padx=10)
    
    def show_question(self):
        """Display current question"""
        question = self.game.get_current_question()
        
        if question is None or self.game.is_finished():
            self.show_results()
            return
        
        # Update progress
        self.progress_label.config(text=self.game.get_progress())
        
        if self.game.mode == "multiple_choice":
            self.show_multiple_choice(question)
        else:
            self.show_camera_mode(question)
    
    def show_multiple_choice(self, question: Dict):
        """Display multiple choice question"""
        self.instruction_label.config(text="")
        
        # Load and display image
        if os.path.exists(question['image']):
            try:
                img = Image.open(question['image'])
                img = img.resize((400, 300), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                self.image_label.config(image=photo)
                self.image_label.image = photo
            except Exception as e:
                print(f"Error loading image: {e}")
                self.image_label.config(text="Image not available", font=("Arial", 16))
        else:
            self.image_label.config(text="Image not found", font=("Arial", 16))
        
        # Clear previous answer buttons
        for widget in self.answers_frame.winfo_children():
            widget.destroy()
        
        # Create answer buttons
        colors = ["#FF6B6B", "#4ECDC4", "#95E1D3", "#F38181", "#AA96DA", "#FCBAD3"]
        
        for idx, answer in enumerate(question['answers']):
            btn = tk.Button(
                self.answers_frame,
                text=answer,
                font=("Arial", 20, "bold"),
                bg=colors[idx % len(colors)],
                fg="white",
                padx=30,
                pady=15,
                command=lambda a=answer: self.check_answer(a),
                cursor="hand2",
                relief=tk.RAISED,
                borderwidth=3
            )
            btn.pack(side=tk.LEFT, padx=10)
    
    def show_camera_mode(self, question: Dict):
        """Display camera recognition mode"""
        # Hide answer buttons
        for widget in self.answers_frame.winfo_children():
            widget.destroy()
        
        # Show instruction
        instruction = f"Show me: {question['correct']}"
        self.instruction_label.config(text=instruction)
        
        # Start camera if not already active
        if not self.camera_active:
            self.start_camera()
    
    def start_camera(self):
        """Start camera capture"""
        if not CV2_AVAILABLE:
            messagebox.showerror("Error", "Camera support not available")
            return
        
        try:
            self.camera = cv2.VideoCapture(0)
            if not self.camera.isOpened():
                messagebox.showerror("Error", "Failed to open camera")
                return
            
            self.camera_active = True
            self.camera_stop = False
            self.camera_button.config(text="📷 Back to Quiz")
            
            # Start camera thread
            self.camera_thread = threading.Thread(target=self.camera_loop, daemon=True)
            self.camera_thread.start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Camera error: {e}")
    
    def camera_loop(self):
        """Camera capture loop (runs in separate thread)"""
        while self.camera_active and not self.camera_stop:
            if self.camera is not None and self.camera.isOpened():
                ret, frame = self.camera.read()
                if ret:
                    self.current_frame = frame.copy()
                    # Convert to RGB for display
                    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    
                    # Add text overlay
                    question = self.game.get_current_question()
                    if question:
                        cv2.putText(
                            frame_rgb,
                            f"Show: {question['correct']}",
                            (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (255, 0, 0),
                            2
                        )
                        cv2.putText(
                            frame_rgb,
                            "Press SPACE to capture",
                            (10, 60),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.7,
                            (0, 255, 0),
                            2
                        )
                    
                    # Resize for display
                    frame_rgb = cv2.resize(frame_rgb, (640, 480))
                    
                    # Convert to PhotoImage
                    img = Image.fromarray(frame_rgb)
                    photo = ImageTk.PhotoImage(img)
                    
                    # Update UI in main thread
                    self.root.after(0, self.update_camera_display, photo)
            
            time.sleep(0.03)  # ~30 FPS
    
    def update_camera_display(self, photo):
        """Update camera display (called from main thread)"""
        self.image_label.config(image=photo)
        self.image_label.image = photo
    
    def stop_camera(self):
        """Stop camera capture"""
        self.camera_stop = True
        self.camera_active = False
        
        if self.camera is not None:
            self.camera.release()
            self.camera = None
        
        if self.camera_thread is not None:
            self.camera_thread.join(timeout=1.0)
            self.camera_thread = None
    
    def toggle_camera_mode(self):
        """Toggle between camera and multiple choice mode"""
        if self.game.mode == "multiple_choice":
            self.game.mode = "camera"
            self.show_question()
        else:
            self.game.mode = "multiple_choice"
            self.stop_camera()
            self.camera_button.config(text="📷 Use Camera")
            self.show_question()
    
    def capture_and_recognize(self):
        """Capture current frame and perform recognition"""
        if self.current_frame is None:
            messagebox.showwarning("Warning", "No camera frame available")
            return
        
        question = self.game.get_current_question()
        if question is None:
            return
        
        # Perform recognition
        is_correct = self.game.recognizer.recognize(
            self.current_frame,
            question['correct'],
            question['type']
        )
        
        if is_correct:
            self.handle_correct_answer()
        else:
            self.handle_incorrect_answer()
    
    def check_answer(self, selected_answer: str):
        """Check selected answer in multiple choice mode"""
        is_correct = self.game.check_answer(selected_answer)
        
        if is_correct:
            self.handle_correct_answer()
        else:
            self.handle_incorrect_answer()
    
    def handle_correct_answer(self):
        """Handle correct answer"""
        self.play_sound("correct")
        self.show_feedback("✅ Correct!", "#4ECDC4")
        
        # Move to next question after delay
        self.root.after(1500, self.next_question)
    
    def handle_incorrect_answer(self):
        """Handle incorrect answer"""
        self.play_sound("wrong")
        self.show_feedback("❌ Try Again!", "#FF6B6B")
    
    def show_feedback(self, message: str, color: str):
        """Show feedback message"""
        feedback_label = tk.Label(
            self.root,
            text=message,
            font=("Arial", 32, "bold"),
            bg=color,
            fg="white",
            padx=40,
            pady=20
        )
        feedback_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Remove after delay
        self.root.after(1200, feedback_label.destroy)
    
    def next_question(self):
        """Move to next question"""
        self.game.next_question()
        
        if self.game.is_finished():
            self.stop_camera()
            self.show_results()
        else:
            self.show_question()
    
    def show_results(self):
        """Show final results"""
        self.stop_camera()
        self.instruction_label.config(text="")
        self.image_label.config(image="")
        
        # Clear answers
        for widget in self.answers_frame.winfo_children():
            widget.destroy()
        
        # Show score
        score_text = f"🎉 Game Complete! 🎉\n\n{self.game.get_score()}"
        percentage = (self.game.score / len(self.game.questions)) * 100
        
        if percentage == 100:
            message = "Perfect! You're amazing! 🌟"
        elif percentage >= 80:
            message = "Great job! 🎊"
        elif percentage >= 60:
            message = "Good work! Keep practicing! 👍"
        else:
            message = "Nice try! Practice makes perfect! 💪"
        
        result_label = tk.Label(
            self.answers_frame,
            text=f"{score_text}\n\n{message}",
            font=("Arial", 24, "bold"),
            bg="#FFE5B4",
            fg="#FF6B6B"
        )
        result_label.pack(pady=20)
    
    def restart_game(self):
        """Restart the game"""
        self.stop_camera()
        self.game.restart()
        self.camera_button.config(text="📷 Use Camera")
        self.show_question()
    
    def open_canva(self):
        """Open Canva in browser"""
        webbrowser.open("https://www.canva.com/")
    
    def play_sound(self, sound_type: str):
        """Play sound effect"""
        if not AUDIO_AVAILABLE:
            return
        
        sound_files = {
            "correct": "sounds/correct.wav",
            "wrong": "sounds/wrong.wav"
        }
        
        sound_file = sound_files.get(sound_type)
        if sound_file and os.path.exists(sound_file):
            try:
                sound = pygame.mixer.Sound(sound_file)
                sound.play()
            except Exception as e:
                print(f"Error playing sound: {e}")
    
    def setup_key_bindings(self):
        """Setup keyboard shortcuts"""
        self.root.bind('<space>', lambda e: self.on_space_key())
    
    def on_space_key(self):
        """Handle space key press"""
        if self.game.mode == "camera" and self.camera_active:
            self.capture_and_recognize()


def main():
    """Main entry point"""
    # Create root window
    root = tk.Tk()
    
    # Create game manager
    game_manager = GameManager("config.json")
    
    # Create UI
    ui = GameUI(root, game_manager)
    ui.setup_key_bindings()
    
    # Start main loop
    root.mainloop()


if __name__ == "__main__":
    main()
