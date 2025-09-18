import cv2

def convert_to_sketch(image_path):
    # Step 1: Read the image
    image = cv2.imread("E:\jutt\zarafa.jpeg")
    if image is None:
        print("❌ Error: Image not found. Check the path.")
          

    # Step 2: Convert to g my.rayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Step 3: Invert the grayscale image
    inverted_image = 255 - gray_image

    # Step 4: Blur the image
    blurred = cv2.GaussianBlur(inverted_image, (21, 21), 0)

    # Step 5: Invert the blurred image
    inverted_blurred = 255 - blurred

    # Step 6: Create the pencil sketch
    sketch = cv2.divide(gray_image, inverted_blurred, scale=256.0)

    # Step 7: Display the original and sketch
    cv2.imshow("Original Image", image)
    cv2.imshow("Pencil Sketch", sketch)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # Optional: Save the sketch
    sketch_path = image_path.replace('.', '_sketch.')
    cv2.imwrite(sketch_path, sketch)
    print(f"✅ Sketch saved at: {sketch_path}")

# === Main Code ===
if __name__ == "__main__":
    image_path = input("📂 Enter the full path of your image: ").strip()
    convert_to_sketch(image_path)
