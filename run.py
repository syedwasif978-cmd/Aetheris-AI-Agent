import sys
import os

# Add src to python path to allow importing the sentient package
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

if __name__ == "__main__":
    from aetheris.main import main
    main()
