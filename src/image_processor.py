from PIL import Image
import numpy as np

def process_image(image_path):
    # Load the image
    image = Image.open(image_path)
    
    # Resize the image to a standard size
    image = image.resize((224, 224))
    
    # Convert the image to a numpy array
    image_array = np.array(image)
    
    # Normalize the image
    normalized_image = image_array / 255.0
    
    return normalized_image