"""Generate a transition with Veo 3.1 Lite."""
import argparse

import veo_api

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("image", help="Public opening frame URL")
parser.add_argument("last_image", help="Public closing frame URL")
parser.add_argument("--prompt", required=True, help="Describe the movement")
args = parser.parse_args()

for url in veo_api.lite_start_end_to_video(
    prompt=args.prompt, image=args.image, last_image=args.last_image
):
    print(url)
