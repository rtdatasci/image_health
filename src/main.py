import argparse
from image_processor import process_image
from llm_analyzer import analyze_image
from journal_matcher import find_similar_images
from summarizer import summarize_descriptions

def main(image_path):
    # Process the input image
    processed_image = process_image(image_path)
    
    # Analyze the image using LLM
    image_features = analyze_image(processed_image)
    
    # Find similar images in the journal database
    similar_images = find_similar_images(image_features)
    
    # Summarize the descriptions of similar images
    summary = summarize_descriptions(similar_images)
    
    print(summary)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze medical images and find similar cases in journals.")
    parser.add_argument("image_path", help="Path to the input image file")
    args = parser.parse_args()
    
    main(args.image_path)

