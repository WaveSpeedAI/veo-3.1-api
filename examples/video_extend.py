"""Veo 3.1 — video-extend with `google/veo3.1/video-extend`.

export WAVESPEED_API_KEY first: https://wavespeed.ai/accesskey
"""
import veo_api

urls = veo_api.video_extend(
    video="https://example.com/your-video.mp4",
    prompt="Describe the result you want",
)
print(urls[0])
