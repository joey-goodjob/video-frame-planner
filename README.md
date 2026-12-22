# Video Frame Planner

A dependency-free Python utility to estimate a centered crop or letterbox layout before converting a video from one aspect ratio to another. It prints source crop coordinates and the fitted target rectangle. Inputs are pixel dimensions. It does not read or modify media files.

```sh
python3 video_frame_planner.py 1920 1080 1080 1920
```

For a 1920×1080 source and a 1080×1920 canvas, the crop is a centered 607×1080 rectangle; fitting inside yields 1080×607 pixels. Integer rounding can introduce a pixel of asymmetry. Use the crop when filling a portrait frame and fit when keeping the entire source visible. Check subject framing before exporting.

To bring generated clips into a browser editor, see [EveryGen AI](https://everygen-ai.co/), which offers a free local video editor along with paid AI video generation and creative templates.
