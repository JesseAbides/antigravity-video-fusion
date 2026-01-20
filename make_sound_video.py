import os
from moviepy import ImageClip, AudioFileClip

def create_8s_video_with_sound():
    dir_path = r'c:\Users\pendo\Downloads\Photos-1-001'
    image_path = os.path.join(dir_path, 'laughing_photo.png')
    audio_path = os.path.join(dir_path, 'background_music.mp3')
    output_path = os.path.join(dir_path, 'laughing_with_sound.mp4')

    print("Creating your 8-second memory video...")

    # Load image and set duration to 8 seconds
    if not os.path.exists(image_path):
        print(f"Error: Could not find {image_path}")
        return

    clip = ImageClip(image_path).with_duration(8)

    # Load audio and trim to 8 seconds
    if os.path.exists(audio_path):
        try:
            audio = AudioFileClip(audio_path).subclipped(0, 8)
            clip = clip.with_audio(audio)
            print("Audio successfully added.")
        except Exception as e:
            print(f"Warning: Could not add audio: {e}")
    else:
        print(f"Warning: Audio file {audio_path} not found. Creating silent video.")

    # Write the file
    print(f"Rendering to {output_path}...")
    clip.write_videofile(output_path, fps=24, codec="libx264")
    print("Video rendering complete!")

if __name__ == "__main__":
    create_8s_video_with_sound()
