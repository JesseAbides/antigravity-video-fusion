import os
import requests
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from moviepy import ImageClip, concatenate_videoclips, AudioFileClip

def download_music(url, output_path):
    if os.path.exists(output_path):
        print(f"Music file already exists at {output_path}")
        return True
    print(f"Downloading music from {url}...")
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        with open(output_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print("Download complete.")
        return True
    except Exception as e:
        print(f"Failed to download music: {e}")
        return False

def add_caption(image_path, text):
    """Adds a meaningful caption at the bottom of the image using Pillow."""
    img = Image.open(image_path).convert("RGB")
    
    # Standardize size for the video (1920x1080)
    target_size = (1920, 1080)
    img.thumbnail((1920, 1080), Image.Resampling.LANCZOS)
    
    # Create background
    background = Image.new('RGB', target_size, (0, 0, 0))
    offset = ((target_size[0] - img.width) // 2, (target_size[1] - img.height) // 2)
    background.paste(img, offset)
    
    draw = ImageDraw.Draw(background)
    
    # Try to load a font
    try:
        # Using a slightly larger font for better readability of the longer messages
        font = ImageFont.truetype("arial.ttf", 55)
    except:
        font = ImageFont.load_default()
        
    # Calculate text position (bottom center)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (target_size[0] - text_width) // 2
    y = target_size[1] - text_height - 80 # Slightly higher up
    
    # Draw semi-transparent background for text (slightly larger rectangle for the message)
    padding = 30
    draw.rectangle([x - padding, y - padding, x + text_width + padding, y + text_height + padding], fill=(0, 0, 0, 160))
    
    # Draw text
    draw.text((x, y), text, font=font, fill=(255, 255, 255))
    
    return np.array(background)

def zoom_in_effect(t, duration):
    """Returns a scaling factor for a smooth zoom-in effect."""
    return 1 + (0.15 * t / duration)

def create_video_preview(directory, music_file, output_video, duration_per_image=5):
    # Map filenames to meaningful captions
    captions_map = {
        "FB_IMG_1572130790273.jpg": "A pillar of strength and a source of endless joy.",
        "IMG_20200105_122204.jpg": "Your presence made every moment a celebration.",
        "IMG_20200614_112519.jpg": "Celebrating a life filled with wisdom and love.",
        "IMG_20200614_112639.jpg": "The steady hand that guided us through every storm.",
        "IMG_20200614_112707.jpg": "A legacy of love that continues to grow in our hearts.",
        "IMG_20201207_135911.jpg": "More than a father, you were my greatest teacher and friend.",
        "IMG_20210627_124654.jpg": "Your smile is etched in our memories forever.",
        "IMG_20211229_192418.jpg": "A man of quiet dignity and immense courage.",
        "IMG_20220104_155930.jpg": "Though you are gone, your spirit remains our guiding light.",
        "IMG_20240104_114925.jpg": "To Wilfredo: Your life was a blessing, your memory a treasure."
    }

    # Get files that are in our map
    files = [f for f in os.listdir(directory) if f in captions_map]
    files.sort() # Keep consistent order

    if not files:
        print("No matching JPG files found for video.")
        return

    clips = []
    print("Processing images with meaningful captions and animations...")
    for filename in files:
        img_path = os.path.join(directory, filename)
        try:
            caption = captions_map[filename]
            img_array = add_caption(img_path, caption)
            
            # Create a clip from the numpy array
            # Increase duration slightly for longer captions
            clip = ImageClip(img_array).with_duration(duration_per_image)
            
            # Add subtle zoom-in animation
            clip = clip.resized(lambda t: zoom_in_effect(t, duration_per_image))
            
            clips.append(clip)
            print(f" Added: {caption}")
        except Exception as e:
            print(f"Error processing {filename}: {e}")

    if not clips:
        print("No clips created.")
        return

    # Concatenate all clips with a crossfade effect if desired, but compose is simpler for now
    print(f"Concatenating {len(clips)} clips...")
    video = concatenate_videoclips(clips, method="compose")

    # Add background music
    try:
        audio = AudioFileClip(music_file)
        if audio.duration > video.duration:
            audio = audio.subclipped(0, video.duration)
        else:
            # If audio is shorter, we just let it end or loop
            video = video.with_duration(min(video.duration, audio.duration))
        
        video = video.with_audio(audio)
    except Exception as e:
        print(f"Error adding audio: {e}")

    # Write the result
    print(f"Rendering final tribute video to {output_video}...")
    video.write_videofile(os.path.join(directory, output_video), fps=24, codec="libx264")
    print(f"Video tribute saved as {output_video} in {directory}")

if __name__ == "__main__":
    dir_path = r'c:\Users\pendo\Downloads\Photos-1-001'
    # Keeping the same music but we could switch to something more somber if needed
    music_url = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-8.mp3"
    music_path = os.path.join(dir_path, "background_music.mp3")
    output_vid = "tribute_preview.mp4"

    if download_music(music_url, music_path):
        create_video_preview(dir_path, music_path, output_vid)
