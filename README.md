Gesture-Based Online Fireboy & Watergirl Game Controller

This project lets you play Fireboy & Watergirl using hand gestures captured through your webcam.
Using MediaPipe, OpenCV, and Python, the system detects your left and right hand gestures and 
maps them to keyboard keypresses, controlling Fireboy (right hand) and Watergirl (left hand) 
inside a browser version of the game.Providing Smooth continuous movement and Press & release logic (no sticky keys)

CONTROLS:
Fireboy (Right Hand)
Move Right → Right-Hand Right swipe Gesture (presses right arrow)
Move Left → Right-Hand Left swipe Gesture (presses left arrow)
Jump → Right-Hand Up Gesture (presses up arrow)

Watergirl (Left Hand)
Move Right → Left-Hand Right swipe Gesture (presses d key)
Move Left → Left-Hand Left swipe Gesture (presses a key)
Jump → Left-Hand Up Gesture (presses w key)

TECH STACKS:
Python
OpenCV
MediaPipe Hands
ctypes (Win32 API) for keyboard input simulation

PROJECT STRUCTURE:
.
├── controller.py          # Main gesture detection & controller logic
├── keys.py            # Keyboard press/release logic (ctypes)
└── requirements.txt   # Project dependencies

HOW TO RUN THIS PROJECT:
1.Clone the reprository:
git clone https://github.com/Carol-here/Gesture-based-FireboyAndWatergirl-OnlineGamePlayer.git

2.install dependencies:
pip install -r requirements.txt

3.Run this project:
python controller.py
(Note after 3rd step a webcam will appear. Move your left hand for Watergirl and right hand for Fireboy)

HOW TO USE:
1.Open Fireboy & Watergirl game in any browser tab.
2.Place your hands clearly in front of the camera.
3.Use gestures to control:
  Tilt right → Move right
  Tilt left → Move left
  Raise hand → Jump

⚠️ NOTES:
Works only on Windows, because the keyboard simulation uses Win32 API.
Lighting must be decent for gesture recognition.

LICENSE:
This project is open-source under the MIT License.
