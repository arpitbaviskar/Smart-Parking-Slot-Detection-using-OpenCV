import cv2
import numpy as np

# Define the size of the paper and the number of slots
paper_size = (1000, 1000)

# Create an image of the paper
paper = np.zeros(paper_size, dtype=np.uint8)

# Set the background color to white
paper[:,:] = 255

# Draw the rectangles on the image
num_slots = 10
slot_size = (200, 200)

# Calculate the spacing between slots
spacing = int((paper_size[0] - slot_size[0]) / (num_slots + 1))

# Create a grid of slots
slots = np.zeros((num_slots, 4), dtype=int)
for i in range(num_slots):
    slots[i] = [spacing + i * (slot_size[0] + spacing), spacing, spacing + (i + 1) * (slot_size[0] + spacing), spacing + slot_size[1]]
for slot in slots:
    cv2.rectangle(paper, (slot[0], slot[1]), (slot[2], slot[3]), (0, 0, 0), 2)

# Save the image to a file
cv2.imwrite('paper_with_slots.png', paper)

# Initialize the video capture object
cap = cv2.VideoCapture(0)

# Define the width and height of the frames
width = 640
height = 480
cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

# Define the color ranges for the parking slot boundaries
lower_bound = np.array([0, 0, 220])
upper_bound = np.array([10, 10, 255])

# Define the kernel size for morphological operations
kernel_size = (5, 5)

while True:
    # Capture a frame from the webcam
    ret, frame = cap.read()

    # Convert the frame to HSV color space
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Create a mask using the defined color ranges
    mask = cv2.inRange(hsv_frame, lower_bound, upper_bound)

    # Perform morphological operations to remove noise and fill gaps
    opening = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel_size)
    closing = cv2.morphologyEx(opening, cv2.MORPH_CLOSE, kernel_size)

    # Find the contours of the parking slots
    contours, _ = cv2.findContours(closing, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Draw the contours on the original frame
    result_frame = cv2.drawContours(frame.copy(), contours, -1, (0, 255, 0), 2)

    # Calculate the number of open parking slots
    open_slots = 0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 5000:  # Define a minimum area threshold for a parking slot
            open_slots += 1

            # Display the number of open parking slots on the frame
            cv2.putText(result_frame, f"Open slots: {open_slots}", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # Display the frame
    cv2.imshow("Frame", result_frame)

    # Exit the loop if the user presses the 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the video capture object and destroy all windows
cap.release()
cv2.destroyAllWindows()