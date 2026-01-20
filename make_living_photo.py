import os
import numpy as np
from moviepy import ImageClip, VideoClip

def create_living_photo():
    dir_path = r'c:\Users\pendo\Downloads\Photos-1-001'
    original_path = os.path.join(dir_path, 'IMG_20200105_122204.jpg')
    laughing_path = os.path.join(dir_path, 'laughing_photo.png')
    audio_path = os.path.join(dir_path, 'background_music.mp3')
    output_path = os.path.join(dir_path, 'cinematic_living_memory.mp4')

    print("Generating Cinematic Living Photo (Manual Animation)...")

    duration = 8
    fps = 30
    transition_start = 3
    transition_duration = 2

    # Load images
    from PIL import Image
    img_orig = Image.open(original_path).convert('RGB')
    img_laugh = Image.open(laughing_path).convert('RGB')
    
    # Target resize to 1920x1080 for HD video
    target_size = (1920, 1080)
    img_orig = img_orig.resize(target_size, Image.Resampling.LANCZOS)
    img_laugh = img_laugh.resize(target_size, Image.Resampling.LANCZOS)
    
    arr_orig = np.array(img_orig)
    arr_laugh = np.array(img_laugh)

    def make_frame(t):
        # Zoom factor: 1.0 to 1.15 over 8 seconds
        zoom = 1.0 + (0.15 * t / duration)
        
        # Calculate crop for zoom effect
        w, h = target_size
        new_w, new_h = int(w / zoom), int(h / zoom)
        x1 = (w - new_w) // 2
        y1 = (h - new_h) // 2
        
        # Determine blending factor (opacity of laughing photo)
        if t < transition_start:
            alpha = 0
        elif t > (transition_start + transition_duration):
            alpha = 1
        else:
            alpha = (t - transition_start) / transition_duration
            
        # Blend the images
        if alpha == 0:
            frame = arr_orig
        elif alpha == 1:
            frame = arr_laugh
        else:
            frame = (arr_orig * (1 - alpha) + arr_laugh * alpha).astype(np.uint8)
            
        # Apply crop and resize for the zoom effect
        frame_img = Image.fromarray(frame)
        frame_zoom = frame_img.crop((x1, y1, x1 + new_w, y1 + new_h)).resize(target_size, Image.Resampling.LANCZOS)
        
        return np.array(frame_zoom)

    # Create the video clip
    video = VideoClip(make_frame, duration=duration)

    # Add audio
    if os.path.exists(audio_path):
        from moviepy import AudioFileClip
        try:
            audio = AudioFileClip(audio_path).subclipped(0, duration)
            video = video.with_audio(audio)
            print("Audio added.")
        except Exception as e:
            print(f"Audio failed: {e}")

    print(f"Rendering to {output_path}...")
    video.write_videofile(output_path, fps=fps, codec="libx264")
    print("Cinematic Living Photo complete!")

if __name__ == "__main__":
    create_living_photo()
