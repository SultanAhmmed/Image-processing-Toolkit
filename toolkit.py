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
            print("Error: Could not read image. Unspported format?")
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

    def save_image(self, path=None):
        """Saves the current image to disk."""
        if self.current_image is None:
            print("No image to save.")
            return

        save_path = path if path else f"processed_{os.path.basename(self.file_path)}"
        cv2.imwrite(save_path, self.current_image)
        print(f"Image saved to: {save_path}")

    def reset(self):
        """Reverts to the original loaded image."""
        if self.original_image is not None:
            self.current_image = self.original_image.copy()
            print("Image reset to original.")


    # --- OPENCV OPERATIONS ---
    def to_grayscale(self):
        """Convert BGR image to GrayScale"""
        if len(self.current_image.shape) == 3:
            self.current_image = cv2.cvtColor(self.current_image,cv2.COLOR_BGR2GRAY)
            print("Converted to Grayscale.")
        else:
            print("Image is already grayscale.")

    def apply_blur(self,kernel_size=5):
        """Applies Gaussian Blur"""
        # Kernel must be odd and possitive
        k_size = kernel_size if kernel_size % 2 != 0 else abs(kernel_size) + 1
        self.current_image = cv2.GaussianBlur(self.current_image, (k_size,k_size), 0)
        print(f"Applied Gaussian Blur (Kernel: {k_size}x{k_size}).")

    def detect_edges(self):
        """Apply Canny edge detection"""
        print("Check")
        if len(self.current_image.shape) == 3:
            print("Please Apply grayscale first.")
            return

        self.current_image = cv2.Canny(self.current_image, 100, 200)
        print("Applied Canny Edge Detection.")


    # --- NUMPY OPERATIONS (Direct Matrix Math) ---
    def adjust_brightness(self, factor=1.5):
        """Adjusts brightness using NumPy array multiplication."""
        # Convert to float32 to prevent overflow/underflow during math
        img_float = self.current_image.astype(np.float32)
        img_float = img_float * factor

        self.current_image = np.clip(img_float, 0, 255).astype(np.uint8)
        print(f"Brightness adjusted by factor: {factor}")

    def apply_threshold(self, thresh_val=127):
        """Applies binary thresholding using NumPy."""
        if len(self.current_image.shape) == 3:
            gray = cv2.cvtColor(self.current_image, cv2.COLOR_BGR2GRAY)
        else:
            gray = self.current_image

        self.current_image = np.where(gray < thresh_val, 255, 0).astype(np.uint8)
        print(f"Applied Binary Threshold at value: {thresh_val}")

    def invert_colors(self):
        """Inverts colors using NumPy subtraction."""
        # 255 - pixel_value
        self.current_image = 255 - self.current_image
        print("Colors inverted (Negative).")





































