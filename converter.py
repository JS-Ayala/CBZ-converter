import subprocess
import os
import re

def natural_key(filename):
    """Helper for natural sorting: splits numbers from text."""
    return [int(text) if text.isdigit() else text.lower()
            for text in re.split(r'(\d+)', filename)]

def get_image_files(folder):
    """Return a naturally sorted list of image file paths."""
    valid_ext = {".png", ".jpg", ".jpeg", ".webp"}
    files = []

    for name in os.listdir(folder):
        ext = os.path.splitext(name)[1].lower()
        if ext in valid_ext:
            files.append(os.path.join(folder, name))

    return sorted(files, key=lambda x: natural_key(os.path.basename(x)))

def build_cwebp_command(input_path, output_path, settings):
    cmd = ["cwebp", 
           input_path, 
           "-q", str(settings["quality"]),
           "-resize", str(settings["max_width"]), "0",]
    
    # Add extra arguments if provided

    if settings["extra_args"]:
        cmd.extend(settings["extra_args"].split())

    # output file
    cmd.extend(["-o", output_path]) 
    return cmd

def convert_image(input_path,output_path, settings):
    """convert single image using cwebp command"""
    cmd = build_cwebp_command(input_path, output_path, settings)

    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.returncode == 0
    except Exception as e:        print(f"Error converting {input_path}: {e}")
    return False





















