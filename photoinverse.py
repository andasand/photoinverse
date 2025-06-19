from PIL import Image

# Step 1: Load the original image
img_path = r"C:\Users\Anand Sandhinti\Downloads\maharajji looking up.jpg"
original = Image.open(img_path).convert("RGB")

# Step 2: Create the mirrored version (flipped horizontally)
mirrored = original.transpose(Image.FLIP_LEFT_RIGHT)

# Step 3: Create a new canvas to place both images side by side
width, height = original.size
combined = Image.new("RGB", (width * 2, height))
combined.paste(original, (0, 0))        # Left: original
combined.paste(mirrored, (width, 0))    # Right: flipped version

# Step 4: Show and save the result
combined.show()
output_path = r"C:\Users\Anand Sandhinti\Downloads\maharajji_self_reflection.jpg"
combined.save(output_path)
print(f"Saved to: {output_path}")
