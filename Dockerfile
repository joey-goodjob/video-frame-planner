FROM python:3.12-slim
WORKDIR /app
COPY video_frame_planner.py /app/video_frame_planner.py
ENTRYPOINT ["python", "/app/video_frame_planner.py"]
