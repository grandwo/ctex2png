import os
import sys
import argparse
from io import BytesIO
from PIL import Image

def find_riff_index(data):
    riff = b'RIFF'
    for i in range(len(data) - len(riff)):
        if data[i:i+len(riff)] == riff:
            return i
    return -1

def convert_ctex_to_png(input_path, output_path):
    try:
        with open(input_path, 'rb') as f:
            data = f.read()
        
        riff_index = find_riff_index(data)
        if riff_index == -1:
            print(f"No RIFF data found in {input_path}")
            return False
        
        dds_data = data[riff_index:]
        img = Image.open(BytesIO(dds_data))
        img.save(output_path, 'PNG')
        return True
    except Exception as e:
        print(f"Error converting {input_path}: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Convert CTEX files to PNG")
    parser.add_argument("input", help="Input CTEX file or directory containing .ctex files")
    parser.add_argument("output", help="Output PNG file or directory for PNG files")
    
    args = parser.parse_args()
    
    if os.path.isfile(args.input):
        # Single file conversion
        if args.input.lower().endswith('.ctex'):
            if args.output.lower().endswith('.png'):
                output_path = args.output
            else:
                # Assume output is a directory
                os.makedirs(args.output, exist_ok=True)
                base_name = os.path.splitext(os.path.basename(args.input))[0]
                output_path = os.path.join(args.output, base_name + '.png')
            
            if convert_ctex_to_png(args.input, output_path):
                print(f"Converted {args.input} to {output_path}")
        else:
            print("Input file must have .ctex extension")
            sys.exit(1)
    
    elif os.path.isdir(args.input):
        # Batch conversion
        if not os.path.exists(args.output):
            os.makedirs(args.output, exist_ok=True)
        elif not os.path.isdir(args.output):
            print("Output must be a directory when input is a directory")
            sys.exit(1)
        
        converted = 0
        for filename in os.listdir(args.input):
            if filename.lower().endswith('.ctex'):
                input_path = os.path.join(args.input, filename)
                output_filename = os.path.splitext(filename)[0] + '.png'
                output_path = os.path.join(args.output, output_filename)
                
                if convert_ctex_to_png(input_path, output_path):
                    converted += 1
                    print(f"Converted {filename} to {output_filename}")
        
        print(f"Conversion complete. {converted} files converted.")
    
    else:
        print("Input must be a valid file or directory")
        sys.exit(1)

if __name__ == "__main__":
    main()
