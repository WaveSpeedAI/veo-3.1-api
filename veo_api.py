"""Veo 3.1 API — Python wrapper for the WaveSpeedAI hosted endpoints.

Each function calls one endpoint through the official `wavespeed` SDK, waits for
the result and returns the list of output URLs. Arguments left as None are not
sent, so the server-side defaults apply.

Set WAVESPEED_API_KEY first: https://wavespeed.ai/accesskey

Generated from the live model schemas; do not edit by hand.
"""
from typing import Any, Dict, List, Optional

import wavespeed

__version__ = "0.1.0"

__all__ = ["MODELS", "upload", "text_to_video", "image_to_video", "reference_to_video", "video_extend", "fast_text_to_video", "fast_image_to_video", "fast_reference_to_video", "fast_video_extend", "lite_text_to_video", "lite_image_to_video", "lite_start_end_to_video"]

#: function name -> WaveSpeedAI model id
MODELS: Dict[str, str] = {
    "text_to_video": "google/veo3.1/text-to-video",
    "image_to_video": "google/veo3.1/image-to-video",
    "reference_to_video": "google/veo3.1/reference-to-video",
    "video_extend": "google/veo3.1/video-extend",
    "fast_text_to_video": "google/veo3.1-fast/text-to-video",
    "fast_image_to_video": "google/veo3.1-fast/image-to-video",
    "fast_reference_to_video": "google/veo3.1-fast/reference-to-video",
    "fast_video_extend": "google/veo3.1-fast/video-extend",
    "lite_text_to_video": "google/veo3.1-lite/text-to-video",
    "lite_image_to_video": "google/veo3.1-lite/image-to-video",
    "lite_start_end_to_video": "google/veo3.1-lite/start-end-to-video",
}


def upload(file: Any) -> str:
    """Upload a local file (path or binary file object) and return its URL."""
    return wavespeed.upload(file)


def _run(name: str, params: Dict[str, Any], timeout: Optional[float], poll_interval: float) -> List[str]:
    payload = {k: v for k, v in params.items() if v is not None}
    result = wavespeed.run(MODELS[name], payload, timeout=timeout, poll_interval=poll_interval)
    return list(result["outputs"])


def text_to_video(
    prompt: str,
    *,
    aspect_ratio: Optional[str] = None,
    duration: Optional[int] = None,
    resolution: Optional[str] = None,
    generate_audio: Optional[bool] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Google Veo 3.1 converts text prompts into videos with synchronized audio at native 1080p for high-quality outputs.

    Model: ``google/veo3.1/text-to-video``

    Args:
        prompt: Text prompt for generation; Positive text prompt.
        aspect_ratio: Aspect ratio of the video. Allowed: 16:9, 9:16. Server default: "16:9".
        duration: The duration of the generated media in seconds. Allowed: 8, 4, 6. Server default: 8.
        resolution: Video resolution. Allowed: 720p, 1080p, 4k. Server default: "1080p".
        generate_audio: Whether to generate audio. Server default: true.
        negative_prompt: Negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "text_to_video",
        {"prompt": prompt, "aspect_ratio": aspect_ratio, "duration": duration, "resolution": resolution, "generate_audio": generate_audio, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )


def image_to_video(
    prompt: str,
    image: str,
    *,
    last_image: Optional[str] = None,
    aspect_ratio: Optional[str] = None,
    duration: Optional[int] = None,
    resolution: Optional[str] = None,
    generate_audio: Optional[bool] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Google Veo 3.1 is an Image-to-Video model that converts images into high-quality videos with native 1080P output for enhanced detail and creative flexibility.

    Model: ``google/veo3.1/image-to-video``

    Args:
        prompt: The positive prompt for the generation.
        image: The image to use for the generation.
        last_image: The end image for generating the output.
        aspect_ratio: The aspect ratio of the generated media. Allowed: 16:9, 9:16. Server default: "16:9".
        duration: The duration of the generated media in seconds. Allowed: 8, 4, 6. Server default: 8.
        resolution: Video resolution. Allowed: 720p, 1080p, 4k. Server default: "1080p".
        generate_audio: Whether to generate audio. Server default: true.
        negative_prompt: The negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "image_to_video",
        {"prompt": prompt, "image": image, "last_image": last_image, "aspect_ratio": aspect_ratio, "duration": duration, "resolution": resolution, "generate_audio": generate_audio, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )


def reference_to_video(
    prompt: str,
    images: List[str],
    *,
    resolution: Optional[str] = None,
    generate_audio: Optional[bool] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Google Veo3.1 Reference-to-Video performs image-to-video generation that preserves a specific subject's appearance and identity from provided reference images, enabling consistent character or product motion across frames.

    Model: ``google/veo3.1/reference-to-video``

    Args:
        prompt: The positive prompt for the generation.
        images: The model will use the provided images as references to generate a video with consistent subjects. For fields that accept images: Accepts 1 to 3 images; Images Assets can be provided via URLs or Base64 encode; You must use one of the following codecs: PNG, JPEG, JPG, WebP; The dimensions of the images must be at least 128*128 pixels; All images are limited to 50MB; The length of the base64 decode must be under 50MB, and it must include an appropriate content type string. Allowed: up to 3 items.
        resolution: Video resolution. Allowed: 720p, 1080p, 4k. Server default: "1080p".
        generate_audio: Whether to generate audio. Server default: true.
        negative_prompt: The negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "reference_to_video",
        {"prompt": prompt, "images": images, "resolution": resolution, "generate_audio": generate_audio, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )


def video_extend(
    video: str,
    prompt: str,
    *,
    resolution: Optional[str] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Extend and continue Veo 3.1 videos with smooth motion, preserved style, and strong scene coherence.

    Model: ``google/veo3.1/video-extend``

    Args:
        video: The video to use for the generation.
        prompt: The positive prompt for the generation.
        resolution: Video resolution. Allowed: 720p, 1080p. Server default: "1080p".
        negative_prompt: The negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "video_extend",
        {"video": video, "prompt": prompt, "resolution": resolution, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )


def fast_text_to_video(
    prompt: str,
    *,
    aspect_ratio: Optional[str] = None,
    duration: Optional[int] = None,
    resolution: Optional[str] = None,
    generate_audio: Optional[bool] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Google Veo 3.1 Fast creates text-to-video with native 1080p and synchronized audio, delivering high-quality videos for creators.

    Model: ``google/veo3.1-fast/text-to-video``

    Args:
        prompt: Text prompt for generation; Positive text prompt.
        aspect_ratio: Aspect ratio of the video. Allowed: 16:9, 9:16. Server default: "16:9".
        duration: The duration of the generated media in seconds. Allowed: 8, 4, 6. Server default: 8.
        resolution: Video resolution. Allowed: 720p, 1080p, 4k. Server default: "1080p".
        generate_audio: Whether to generate audio. Server default: true.
        negative_prompt: Negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "fast_text_to_video",
        {"prompt": prompt, "aspect_ratio": aspect_ratio, "duration": duration, "resolution": resolution, "generate_audio": generate_audio, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )


def fast_image_to_video(
    prompt: str,
    image: str,
    *,
    last_image: Optional[str] = None,
    aspect_ratio: Optional[str] = None,
    duration: Optional[int] = None,
    resolution: Optional[str] = None,
    generate_audio: Optional[bool] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Google Veo 3.1 Fast is an Image-to-Video model with native 1080p output for high-detail videos from images and fast performance.

    Model: ``google/veo3.1-fast/image-to-video``

    Args:
        prompt: The positive prompt for the generation.
        image: The image to use for the generation.
        last_image: The end image for generating the output.
        aspect_ratio: The aspect ratio of the generated media. Allowed: 16:9, 9:16. Server default: "16:9".
        duration: The duration of the generated media in seconds. Allowed: 8, 4, 6. Server default: 8.
        resolution: Video resolution. Allowed: 720p, 1080p, 4k. Server default: "1080p".
        generate_audio: Whether to generate audio. Server default: true.
        negative_prompt: The negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "fast_image_to_video",
        {"prompt": prompt, "image": image, "last_image": last_image, "aspect_ratio": aspect_ratio, "duration": duration, "resolution": resolution, "generate_audio": generate_audio, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )


def fast_reference_to_video(
    prompt: str,
    images: List[str],
    *,
    aspect_ratio: Optional[str] = None,
    resolution: Optional[str] = None,
    generate_audio: Optional[bool] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Google Veo 3.1 Fast Reference-to-Video generates 8-second videos from up to three reference images using the official Veo predictLongRunning endpoint with referenceImages assets.

    Model: ``google/veo3.1-fast/reference-to-video``

    Args:
        prompt: Positive prompt describing the desired video motion, scene, and camera behavior.
        images: Reference images used as asset references. Upload 1 to 3 PNG, JPEG, JPG, or WebP images. Allowed: up to 3 items.
        aspect_ratio: Aspect ratio of the generated video. Allowed: 16:9, 9:16. Server default: "16:9".
        resolution: Video resolution. Allowed: 720p, 1080p. Server default: "720p".
        generate_audio: Whether to generate audio. Server default: false.
        negative_prompt: Negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "fast_reference_to_video",
        {"prompt": prompt, "images": images, "aspect_ratio": aspect_ratio, "resolution": resolution, "generate_audio": generate_audio, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )


def fast_video_extend(
    video: str,
    prompt: str,
    *,
    resolution: Optional[str] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Extend Veo 3.1 videos in 7-second steps with the Fast endpoint—quick, coherent continuation that preserves style and motion, output as a single merged clip.

    Model: ``google/veo3.1-fast/video-extend``

    Args:
        video: The video to use for the generation.
        prompt: The positive prompt for the generation.
        resolution: Video resolution. Allowed: 720p, 1080p. Server default: "1080p".
        negative_prompt: The negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "fast_video_extend",
        {"video": video, "prompt": prompt, "resolution": resolution, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )


def lite_text_to_video(
    prompt: str,
    *,
    aspect_ratio: Optional[str] = None,
    duration: Optional[int] = None,
    resolution: Optional[str] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Google Veo 3.1 Lite generates high-fidelity videos with native audio from text prompts, optimized for cost efficiency.

    Model: ``google/veo3.1-lite/text-to-video``

    Args:
        prompt: Text prompt for generation; Positive text prompt.
        aspect_ratio: Aspect ratio of the video. Allowed: 16:9, 9:16. Server default: "16:9".
        duration: The duration of the generated media in seconds. Allowed: 8, 6, 4. Server default: 6.
        resolution: Video resolution. Allowed: 720p, 1080p. Server default: "720p".
        negative_prompt: Negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "lite_text_to_video",
        {"prompt": prompt, "aspect_ratio": aspect_ratio, "duration": duration, "resolution": resolution, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )


def lite_image_to_video(
    prompt: str,
    image: str,
    *,
    aspect_ratio: Optional[str] = None,
    duration: Optional[int] = None,
    resolution: Optional[str] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Google Veo 3.1 Lite transforms static images into high-fidelity videos with native audio.

    Model: ``google/veo3.1-lite/image-to-video``

    Args:
        prompt: The positive prompt for the generation.
        image: The image to use for the generation.
        aspect_ratio: The aspect ratio of the generated media. Allowed: 16:9, 9:16. Server default: "16:9".
        duration: The duration of the generated media in seconds. Allowed: 8, 6, 4. Server default: 8.
        resolution: Video resolution. Allowed: 720p, 1080p. Server default: "720p".
        negative_prompt: The negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "lite_image_to_video",
        {"prompt": prompt, "image": image, "aspect_ratio": aspect_ratio, "duration": duration, "resolution": resolution, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )


def lite_start_end_to_video(
    prompt: str,
    image: str,
    last_image: str,
    *,
    aspect_ratio: Optional[str] = None,
    resolution: Optional[str] = None,
    negative_prompt: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Google Veo 3.1 Lite Start-End-to-Video generates videos by interpolating between start and end keyframe images.

    Model: ``google/veo3.1-lite/start-end-to-video``

    Args:
        prompt: The positive prompt for the generation.
        image: The image to use for the generation.
        last_image: The last image to use for the generation.
        aspect_ratio: The aspect ratio of the generated media. Allowed: 16:9, 9:16. Server default: "16:9".
        resolution: Video resolution. Allowed: 720p, 1080p. Server default: "720p".
        negative_prompt: The negative prompt for the generation.
        seed: The random seed to use for the generation.
        timeout: Maximum seconds to wait for the result (None = no limit).
        poll_interval: Seconds between status checks.

    Returns:
        List of output URLs.
    """
    return _run(
        "lite_start_end_to_video",
        {"prompt": prompt, "image": image, "last_image": last_image, "aspect_ratio": aspect_ratio, "resolution": resolution, "negative_prompt": negative_prompt, "seed": seed},
        timeout,
        poll_interval,
    )
