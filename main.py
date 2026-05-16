"""Entry point -- run `python main.py` to open the 4D viewer.

Controls:
    mouse drag   orbit the 3D camera
    scroll       zoom
    space        pause / resume the 4D rotation
    close window quit
"""

from fourd.app import TesseractViewer


def main():
    print("Opening the 4D tesseract viewer...")
    print("  drag = orbit   scroll = zoom   space = pause   close = quit")
    TesseractViewer().run()


if __name__ == "__main__":
    main()
