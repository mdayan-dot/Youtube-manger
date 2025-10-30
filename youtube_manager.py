import json
from pathlib import Path
from json import JSONDecodeError


def get_data_file() -> Path:
    """Return a Path to the data file located next to this script."""
    return Path(__file__).parent / "youtube.txt"


def load_data():
    data_file = get_data_file()
    if not data_file.exists():
        return []
    try:
        with data_file.open("r", encoding="utf-8") as file:
            # json.load can raise JSONDecodeError if file is empty or corrupt
            return json.load(file) or []
    except JSONDecodeError:
        # Treat empty / invalid JSON as no data rather than crashing
        return []


def save_data_helper(videos):
    data_file = get_data_file()
    data_file.parent.mkdir(parents=True, exist_ok=True)
    with data_file.open("w", encoding="utf-8") as file:
        json.dump(videos, file, indent=2, ensure_ascii=False)

def list_all_videos(videos):
    if not videos:
        print("No videos found.")
        return
    for index, video in enumerate(videos, start=1):
        name = video.get('name', '<unknown>') if isinstance(video, dict) else str(video)
        time = video.get('time', '') if isinstance(video, dict) else ''
        print(f"{index}. {name} ({time})")

def add_video(videos):
    name = input("Enter video name: ").strip()
    if not name:
        print("Video name cannot be empty. Aborting add.")
        return
    time = input("Enter video time: ").strip()
    videos.append({"name": name, "time": time})
    save_data_helper(videos)
    print("Video added successfully!")

def update_video(videos):
    list_all_videos(videos)
    try:
        index = int(input("Enter the video number to update: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if 1 <= index <= len(videos):
        name = input("Enter new video name: ").strip()
        time = input("Enter new video time: ").strip()
        if not name:
            print("Video name cannot be empty. Aborting update.")
            return
        videos[index - 1] = {'name': name, 'time': time}
        save_data_helper(videos)
        print("Video updated successfully!")
    else:
        print("Invalid index")

def delete_video(videos):
    list_all_videos(videos)
    try:
        index = int(input("Enter the video number to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if 1 <= index <= len(videos):
        videos.pop(index - 1)
        save_data_helper(videos)
        print("Video deleted successfully!")
    else:
        print("Invalid index")

def main():
    videos = load_data()
    while True:
        print("\nYouTube Manager | Choose an option")
        print("1. List all YouTube videos")
        print("2. Add a YouTube video")
        print("3. Update a YouTube video details")
        print("4. Delete a YouTube video")
        print("5. Exit")

        choice = input("Enter your choice: ")

        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                print("Exiting...")
                break
            case _:
                print("Invalid choice. Try again!")

if __name__ == "__main__":
    main()
