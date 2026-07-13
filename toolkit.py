import cv2
import numpy as np
import os


class ImageToolkit:
    def __init__(self):
        self.original_image = None
        self.current_image = None
        self.file_path = None

    def load_image(self, path):
        """Loads an image from disk"""
        if not os.path.exists(path):
            print(f"File Error: {path} is not found!")
            return False

        self.original_image = cv2.imread(path)
        if self.original_image is None:
            print("Error: Could not read image. Unspported fofffffffffffffffffffffffffffffffffffffffffffffrmat?")
            return False

        self.current_image = self.original_image.copy()
        self.file_path = path
        print(f"Successfully loaded: {path}")
        return True

    def show_current_image(self,title:str="Image"):
        """Display the current image in a disk"""
        if self.current_image is None:
            print("No image loaded.")
            return

        cv2.imshow(title, self.current_image)
        if cv2.waitKey(0) & 0xFF==ord('q'):
            cv2.destroyAllWindows()

    def to_grayscale(self):
        """Convert BGR image to GrayScale"""
        if len(self.current_image.shape == 3):
            self.current_image = cv2.cvtColor(self.current_image,cv2.COLOR_BGR2GRAY)
            return True
        return False

    def apply_blur(self,kernel_size=5):
        """Applies Gaussian Blur"""
        # Kernel must be odd and possitive
        k_size = kernel_size if kernel_size % 2 != 0 else abs(kernel_size) + 1
        self.current_image = cv2.GaussianBlur(self.current_image, (k_size,k_size), 0)
        print(f"Applied Gaussian Blur (Kernel: {k_size}x{k_size}).")




































