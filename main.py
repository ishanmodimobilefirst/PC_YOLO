# from ultralytics import YOLO
# import cv2

# # Initialize YOLOv8 model with tracking
# model = YOLO("yolov8n.pt")  # Load the model
# model.track  # Ensure tracking is enabled (this is a method, not a property)

# # Input video path
# input_video_path = "/Users/mobilefirst/Downloads/istockphoto-481273390-640_adpp_is.mp4"
# cap = cv2.VideoCapture(input_video_path)

# # Check if video opened successfully
# if not cap.isOpened():
#     print("Error opening video file")
#     exit()

# # Get video properties for output
# fps = cap.get(cv2.CAP_PROP_FPS)
# width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
# fourcc = cv2.VideoWriter_fourcc(*"mp4v")  # Codec for mp4 format

# # Output video path
# output_video_path = "output_video.mp4"
# out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

# # Counting line y-coordinate
# line_position = 300

# # Confidence threshold
# conf_threshold = 0.3

# # Counters
# count_in = 0
# count_out = 0

# # To track previous center positions for counting
# track_history = {}

# def get_center(box):
#     x1, y1, x2, y2 = box
#     return int((x1 + x2) / 2), int((y1 + y2) / 2)

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     # Run YOLO model with tracking enabled
#     results = model.track(frame, persist=True)[0]  # Enable tracking with persist=True
#     current_centers = {}

#     for box in results.boxes:
#         if int(box.cls) == 0 and box.conf >= conf_threshold:  # Class 0 is for person
#             coords = box.xyxy.tolist()[0]  # Extract the inner list
#             x1, y1, x2, y2 = map(int, coords)  # Unpack the flat list
#             cid = int(box.id[0]) if (hasattr(box, 'id') and box.id is not None) else None
#             if cid is not None:  # Only process if tracking ID is available
#                 cx, cy = get_center((x1, y1, x2, y2))
#                 current_centers[cid] = (cx, cy)
#                 cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
#                 cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)

#     # Draw counting line
#     cv2.line(frame, (0, line_position), (frame.shape[1], line_position), (255, 0, 0), 2)

#     # Counting logic
#     for tid in current_centers:
#         cx, cy = current_centers[tid]
#         if tid in track_history:
#             prev_cx, prev_cy = track_history[tid]
#             if prev_cy < line_position <= cy:
#                 count_out += 1
#             elif prev_cy > line_position >= cy:
#                 count_in += 1
#         track_history[tid] = (cx, cy)

#     # Display counts on frame
#     cv2.putText(frame, f"In Count: {count_in}", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 128, 0), 2)
#     cv2.putText(frame, f"Out Count: {count_out}", (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

#     # Write annotated frame to output video
#     out.write(frame)

#     # Show live frame
#     cv2.imshow("People Counter", frame)
#     if cv2.waitKey(1) == 27:  # ESC key to exit
#         break

# cap.release()
# out.release()
# cv2.destroyAllWindows()

from ultralytics import YOLO
import cv2

# Initialize YOLOv8 model with tracking
model = YOLO("yolov8n.pt")  # Load the model
model.track  # Ensure tracking is enabled (this is a method, not a property)

# Input video path
input_video_path = "/Users/mobilefirst/Downloads/istockphoto-481273390-640_adpp_is.mp4"
cap = cv2.VideoCapture(input_video_path)

# Check if video opened successfully
if not cap.isOpened():
    print("Error opening video file")
    exit()

# Get video properties for output
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fourcc = cv2.VideoWriter_fourcc(*"mp4v")  # Codec for mp4 format

# Output video path
output_video_path = "output_video.mp4"
out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

# Confidence threshold
conf_threshold = 0.3

def get_center(box):
    x1, y1, x2, y2 = box
    return int((x1 + x2) / 2), int((y1 + y2) / 2)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLO model with tracking enabled
    results = model.track(frame, persist=True)[0]  # Enable tracking with persist=True
    person_count = 0

    for box in results.boxes:
        if int(box.cls) == 0 and box.conf >= conf_threshold:  # Class 0 is for person
            coords = box.xyxy.tolist()[0]  # Extract the inner list
            x1, y1, x2, y2 = map(int, coords)  # Unpack the flat list
            cx, cy = get_center((x1, y1, x2, y2))
            person_count += 1
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)

    # Display total person count on frame
    cv2.putText(frame, f"Total Persons: {person_count}", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 128, 0), 2)

    # Write annotated frame to output video
    out.write(frame)

    # Show live frame
    cv2.imshow("People Counter", frame)
    if cv2.waitKey(1) == 27:  # ESC key to exit
        break

cap.release()
out.release()
cv2.destroyAllWindows()

