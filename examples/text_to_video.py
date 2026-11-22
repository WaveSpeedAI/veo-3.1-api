"""Veo 3.1 — text-to-video with `google/veo3.1/text-to-video`.

export WAVESPEED_API_KEY first: https://wavespeed.ai/accesskey
"""
import veo_api

urls = veo_api.text_to_video(
    prompt="A slow cinematic dolly shot through a rain-soaked neon night market, reflections on the pavement",
)
print(urls[0])
