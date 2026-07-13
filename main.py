from toolkit import ImageToolkit

def main():
    toolkit = ImageToolkit()
    while True:
        print("="*30)
        print("1. To Load Image")
        print("2. To View Image")
        print("0. To Exit")
        print("="*30)

        choice = int(input("Enter your choice:"))
        if choice == 1:
            image_path = input("Enter image full path: ")
            toolkit.load_image(image_path)

        elif choice == 2:
            toolkit.show_current_image("Cat Image")

        elif choice == 0:
            break



if __name__ == "__main__":
    main()
