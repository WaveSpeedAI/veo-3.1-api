"""Veo 3.1 — reference-to-video with `google/veo3.1/reference-to-video`.

export WAVESPEED_API_KEY first: https://wavespeed.ai/accesskey
"""
import veo_api

urls = veo_api.reference_to_video(
    prompt="Describe the result you want",
    images=["https://example.com/your-image.jpg"],
)
print(urls[0])
