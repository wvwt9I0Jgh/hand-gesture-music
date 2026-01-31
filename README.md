# Hand Gesture Music Project

This project utilizes computer vision techniques to detect hand gestures and generate sound notes based on finger positions. The primary goal is to recognize when the user's fingertips touch the thumb, triggering a sound note.

## Project Structure

```
hand-gesture-music
├── src
│   ├── main.py                # Entry point of the application
│   ├── hand_detector.py       # Hand detection logic
│   ├── finger_tracker.py      # Finger tracking functionality
│   ├── gesture_recognizer.py  # Gesture recognition logic
│   ├── sound_generator.py      # Sound playback functionality
│   └── utils
│       └── helpers.py         # Utility functions
├── sounds
│   └── .gitkeep               # Placeholder for sound files
├── config
│   └── settings.py            # Configuration settings
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

## Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd hand-gesture-music
   ```

2. **Install dependencies**:
   Ensure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure settings**:
   Modify `config/settings.py` to set your camera and sound file paths as needed.

## Usage Guidelines

1. Run the application:
   ```bash
   python src/main.py
   ```

2. Position your hand in front of the camera. The application will detect your hand and track your fingers.

3. Bring your fingertips close to your thumb to trigger a sound note.

## Overview of Functionality

- **Hand Detection**: The application uses OpenCV to detect the user's hand in real-time video frames.
- **Finger Tracking**: It tracks the position of the user's fingers and identifies the fingertips.
- **Gesture Recognition**: The application recognizes when the fingertips touch the thumb and generates a signal.
- **Sound Generation**: Upon recognizing the gesture, a sound note is played.

## Contributing

Feel free to submit issues or pull requests to enhance the functionality of this project.