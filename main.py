from toolkit import ImageToolkit

def main():
    toolkit = ImageToolkit()
    while True:
        print("="*30)
        print("1. To Load Image")
        print("2. To View Image")
        print("3. Convert to Grayscale")
        print("4. Apply Gaussian Blur")
        print("5. Detect Edges (Canny)")
        print("6. Adjust Brightness (NumPy)")
        print("7. Apply Threshold (NumPy)")
        print("8. Invert Colors (Negative)")
        print("9. Reset to Original")
        print("10. Save Image")
        print("0. To Exit")
        print("="*30)

        choice = int(input("Enter your choice:"))
        if choice == 1:
            image_path = input("Enter image full path: ")
            toolkit.load_image(image_path)
        elif choice == 2:
            toolkit.show_current_image("Cat Image")
        elif choice == 3:
            toolkit.to_grayscale()
        elif choice == 4:
            toolkit.apply_blur()
        elif choice == 5:
            toolkit.detect_edges()
        elif choice == 6:
            toolkit.adjust_brightness()
        elif choice == 7:
            toolkit.apply_threshold()
        elif choice == 8:
            toolkit.invert_colors()
        elif choice == 9:
            toolkit.reset()
        elif choice == 10:
            toolkit.save_image()
        elif choice == 0:
            print("Good Bye!")
            break


        # assets/cat.jpg
if __name__ == "__main__":
    main()
