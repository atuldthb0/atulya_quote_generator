import os
from PIL import Image, ImageDraw, ImageFont
import pandas as pd
from datetime import datetime
import requests


def draw_quote_with_highlights(draw, text, keywords, position, max_width, font_regular, font_bold, line_height):
    """
    Draws quote text word-by-word with keyword highlighting.
    Handles word wrapping manually to avoid multiline textlength errors.
    Returns the final Y position after drawing.
    """
    words = text.split()
    x_start, y = position
    space_width = draw.textlength(" ", font=font_regular)

    # Build wrapped lines as list of (word, font) tuples
    lines = []
    current_line = []
    current_width = 0

    for word in words:
        clean_word = word.lower().strip(".,!?\"'")
        font = font_bold if clean_word in keywords else font_regular
        word_width = draw.textlength(word, font=font)

        if current_line and current_width + space_width + word_width > max_width:
            lines.append(current_line)
            current_line = [(word, font)]
            current_width = word_width
        else:
            if current_line:
                current_width += space_width
            current_line.append((word, font))
            current_width += word_width

    if current_line:
        lines.append(current_line)

    # Render each line word-by-word
    for line in lines:
        x = x_start
        for i, (word, font) in enumerate(line):
            color = "red" if font == font_bold else "white"
            draw.text((x, y), word, fill=color, font=font)
            x += draw.textlength(word, font=font)
            if i < len(line) - 1:
                x += space_width
        y += line_height

    return y


def generate_quote_images(template_path, quotes_path, font_regular_path, font_bold_path, output_dir):
    """
    Generates quote images using the provided template, quotes, and fonts.
    """
    os.makedirs(output_dir, exist_ok=True)

    quotes_df = pd.read_csv(quotes_path)
    quotes = quotes_df["Quote"].tolist()

    # Scale font for 4320×5400 canvas — 30px was too small
    FONT_SIZE = 220
    font_regular = ImageFont.truetype(font_regular_path, FONT_SIZE)
    font_bold = ImageFont.truetype(font_bold_path, FONT_SIZE)

    keywords = {"genuine", "pure", "clean", "real", "truth"}

    PADDING = 300
    IMG_WIDTH = 4320
    MAX_TEXT_WIDTH = IMG_WIDTH - (PADDING * 2)
    LINE_HEIGHT = FONT_SIZE + 40  # a bit of breathing room between lines

    for quote in quotes:
        # Re-open (copy) template each iteration — avoids drawing on previous quote
        template = Image.open(template_path).copy()
        draw = ImageDraw.Draw(template)

        draw_quote_with_highlights(
            draw=draw,
            text=quote,
            keywords=keywords,
            position=(PADDING, PADDING),
            max_width=MAX_TEXT_WIDTH,
            font_regular=font_regular,
            font_bold=font_bold,
            line_height=LINE_HEIGHT,
        )

        date_str = datetime.now().strftime("%Y%m%d")
        # Sanitize first 3 words for use in filename
        first_words = "_".join(
            "".join(c for c in w if c.isalnum()) for w in quote.split()[:3]
        )
        filename = f"AtulyaWorld_{date_str}_{first_words}.png"
        output_path = os.path.join(output_dir, filename)
        template.save(output_path)
        print(f"Generated: {output_path}")


def post_to_pixelfed(image_path, access_token, instance_url, status=""):
    """
    Posts an image to Pixelfed using the Mastodon-compatible API.
    """
    headers = {"Authorization": f"Bearer {access_token}"}

    # Step 1 — Upload media
    with open(image_path, "rb") as f:
        media_response = requests.post(
            f"{instance_url}/api/v1/media",
            headers=headers,
            files={"file": f},
        )

    if not media_response.ok:
        print(f"Failed to upload media: {media_response.text}")
        return

    media_id = media_response.json()["id"]

    # Step 2 — Create post
    post_response = requests.post(
        f"{instance_url}/api/v1/statuses",
        headers=headers,
        json={
            "status": status,
            "media_ids": [media_id],
            "visibility": "public",
        },
    )

    if post_response.ok:
        print(f"Posted to Pixelfed: {post_response.json()['url']}")
    else:
        print(f"Failed to post: {post_response.text}")


if __name__ == "__main__":
    generate_quote_images(
        template_path="templates/template.png",
        quotes_path="quotes/quotes.csv",
        font_regular_path="fonts/CabinetGrotesk-Medium.ttf",
        font_bold_path="fonts/CabinetGrotesk-Bold.ttf",
        output_dir="output",
    )

    # Uncomment to post all generated images to Pixelfed
    # ACCESS_TOKEN = "YOUR_TOKEN_HERE"
    # INSTANCE_URL = "https://gram.social"
    # for filename in sorted(os.listdir("output")):
    #     if filename.endswith(".png"):
    #         post_to_pixelfed(
    #             image_path=os.path.join("output", filename),
    #             access_token=ACCESS_TOKEN,
    #             instance_url=INSTANCE_URL,
    #             status="#AtulyaWorld",
    #         )