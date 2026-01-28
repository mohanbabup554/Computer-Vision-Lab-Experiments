def main():
    print("=" * 60)
    print("Watch Recognition using OpenCV - General Object Detection")
    print("=" * 60)

    # ✅ UPDATED IMAGE PATH
    sample_image_path = r'C:\Users\Rathn\OneDrive\Desktop\cv lab\round-watch-flat-style_78370-8103.jpg'

    if not os.path.exists(sample_image_path):
        print(f"\nError: '{sample_image_path}' not found.")
        return

    print(f"\nUsing image: {sample_image_path}")

    print("\n" + "-" * 40)
    print("Method 1: MobileNet-SSD Object Detection")
    print("-" * 40)

    result_image, detected = recognize_objects(sample_image_path)
    if result_image is not None:
        cv2.imshow("MobileNet-SSD Detection", result_image)

    print("\n" + "-" * 40)
    print("Method 2: Circle Detection (Watch Face)")
    print("-" * 40)

    result_image2, edges = recognize_watch_cascade(sample_image_path)
    if result_image2 is not None: