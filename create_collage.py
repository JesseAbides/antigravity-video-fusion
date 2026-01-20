import os
from PIL import Image

def create_collage(directory, output_file, thumb_size=(600, 600), grid_cols=5):
    # Get all .jpg files
    files = [f for f in os.listdir(directory) if f.lower().endswith('.jpg')]
    # Exclude the output file if it already exists
    files = [f for f in files if f != output_file]
    
    if not files:
        print("No JPG files found.")
        return

    # Sort files to keep it consistent
    files.sort()
    
    # Take only the first 10 for this specific request if needed, 
    # but we can handle all found.
    num_images = len(files)
    grid_rows = (num_images + grid_cols - 1) // grid_cols
    
    # Create canvas
    canvas_w = grid_cols * thumb_size[0]
    canvas_h = grid_rows * thumb_size[1]
    collage = Image.new('RGB', (canvas_w, canvas_h), (255, 255, 255))
    
    for index, filename in enumerate(files):
        img_path = os.path.join(directory, filename)
        try:
            with Image.open(img_path) as img:
                # Resize image to fit the thumbnail size (square for neatness)
                # We use Image.LANCZOS for high-quality downsampling
                img.thumbnail(thumb_size)
                
                # To make it a perfect square collage, we center it
                thumb = Image.new('RGB', thumb_size, (255, 255, 255))
                offset_x = (thumb_size[0] - img.width) // 2
                offset_y = (thumb_size[1] - img.height) // 2
                thumb.paste(img, (offset_x, offset_y))
                
                # Calculate position on canvas
                col = index % grid_cols
                row = index // grid_cols
                collage.paste(thumb, (col * thumb_size[0], row * thumb_size[1]))
        except Exception as e:
            print(f"Error processing {filename}: {e}")
            
    collage.save(os.path.join(directory, output_file))
    print(f"Collage saved as {output_file} in {directory}")

if __name__ == "__main__":
    dir_path = r'c:\Users\pendo\Downloads\Photos-1-001'
    output = 'collage.jpg'
    create_collage(dir_path, output)
