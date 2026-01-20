import os
from moviepy import ImageClip, concatenate_videoclips

def create_laughing_video():
    dir_path = r'c:\Users\pendo\Downloads\Photos-1-001'
    original_path = os.path.join(dir_path, 'IMG_20200105_122204.jpg')
    laughing_path = os.path.join(dir_path, 'laughing_photo.png')
    output_path = os.path.join(dir_path, 'family_laughing.mp4')

    print("Generating living memory video...")

    # Load the clips
    # Clip 1: The original still (2 seconds)
    original_clip = ImageClip(original_path).with_duration(2)
    
    # Clip 2: The laughing version (3 seconds)
    laughing_clip = ImageClip(laughing_path).with_duration(3)

    # Set the transition (1 second dissolve)
    # We want original to fade into laughing
    video = concatenate_videoclips([original_clip, laughing_clip], method="compose", padding=-1)

    print(f"Rendering to {output_path}...")
    video.write_videofile(output_path, fps=24, codec="libx264")
    print("Video creation complete!")

if __name__ == "__main__":
    create_laughing_video()
