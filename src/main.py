from camera import run_camera
from video import run_video


def main():

    print("=" * 40)
    print("Real-Time Object Detection")
    print("=" * 40)
    print("1. Webcam")
    print("2. Video")

    choice = input("\nSelect option: ")

    if choice == "1":

        run_camera()

    elif choice == "2":

        path = input("Enter video path: ")

        run_video(path)

    else:

        print("Invalid option")


if __name__ == "__main__":
    main()