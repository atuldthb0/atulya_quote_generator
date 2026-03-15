# Atulya Quote Generator
# Copyright (C) 2025 Atulya World
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import os
from PIL import Image, ImageDraw, ImageFont
import pandas as pd
from datetime import datetime
import requests
import string
import subprocess
import json
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def draw_quote_with_highlights(draw, text, position, max_width, font_regular, font_bold, line_height):
    """
    Draws quote text word-by-word with punctuation in red.
    All words are white, punctuation is red.
    """
    words = text.split()
    x_start, y = position   
    space_width = draw.textlength(" ", font=font_regular)

    # Build wrapped lines
    lines = []
    current_line = []
    current_width = 0

    for word in words:
        font = font_regular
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
            # Handle words with punctuation
            if any(p in word for p in string.punctuation):
                word_parts = []
                current_part = ""
                
                for char in word:
                    if char in string.punctuation:
                        if current_part:
                            word_parts.append((current_part, False))
                            current_part = ""
                        word_parts.append((char, True))
                    else:
                        current_part += char
                
                if current_part:
                    word_parts.append((current_part, False))
                
                # Draw each part
                for part, is_punctuation in word_parts:
                    color = "red" if is_punctuation else "white"
                    draw.text((x, y), part, fill=color, font=font_regular)
                    x += draw.textlength(part, font=font_regular)
            else:
                # Word without punctuation - all white
                draw.text((x, y), word, fill="white", font=font_regular)
                x += draw.textlength(word, font=font_regular)
            
            # Add space after word (except last)
            if i < len(line) - 1:
                x += space_width
        
        # Move to next line
        y += line_height

    return y


def calculate_text_height(draw, text, max_width, font_regular, font_bold, line_height):
    """
    Calculates the total height needed to render the quote with word wrapping.
    """
    words = text.split()
    space_width = draw.textlength(" ", font=font_regular)

    # Build wrapped lines
    lines = []
    current_line = []
    current_width = 0

    for word in words:
        font = font_regular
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

    return len(lines) * line_height


def generate_quote_images(template_path, quotes_path, font_regular_path, font_bold_path, output_dir):
    """
    Generates quote images using the provided template, quotes, and fonts.
    """
    os.makedirs(output_dir, exist_ok=True)

    # Read quotes from CSV file
    quotes_df = pd.read_csv(quotes_path)
    quotes = quotes_df["Quote"].tolist()

    # Set font size
    FONT_SIZE = 220
    font_regular = ImageFont.truetype(font_regular_path, FONT_SIZE)
    font_bold = ImageFont.truetype(font_bold_path, FONT_SIZE)

    # Layout constants
    PADDING = 300
    IMG_WIDTH = 4320
    IMG_HEIGHT = 5400
    MAX_TEXT_WIDTH = IMG_WIDTH - (PADDING * 2)
    LINE_HEIGHT = FONT_SIZE + 40

    generated_files = []  # Store paths of generated files

    for quote in quotes:
        # Open template and create a copy
        template = Image.open(template_path).copy()
        draw = ImageDraw.Draw(template)

        # Calculate text height for centering
        text_height = calculate_text_height(
            draw=draw,
            text=quote,
            max_width=MAX_TEXT_WIDTH,
            font_regular=font_regular,
            font_bold=font_bold,
            line_height=LINE_HEIGHT
        )

        # Calculate centered Y position
        start_y = (IMG_HEIGHT - text_height) // 2

        # Draw the quote
        draw_quote_with_highlights(
            draw=draw,
            text=quote,
            position=(PADDING, start_y),
            max_width=MAX_TEXT_WIDTH,
            font_regular=font_regular,
            font_bold=font_bold,
            line_height=LINE_HEIGHT,
        )

        # Generate filename
        date_str = datetime.now().strftime("%Y%m%d")
        first_words = "_".join(
            "".join(c for c in w if c.isalnum()) for w in quote.split()[:3]
        )
        filename = f"AtulyaWorld_{date_str}_{first_words}.png"
        output_path = os.path.join(output_dir, filename)
        
        # Save the image
        template.save(output_path)
        print(f"Generated: {output_path}")
        
        # Store for potential posting
        generated_files.append({
            'path': output_path,
            'quote': quote,
            'filename': filename
        })

    return generated_files


def post_to_pixelfed_curl(image_path, access_token, instance_url, quote_text):
    """
    Use curl command (which worked) instead of requests library to avoid header size issues
    """
    try:
        # Step 1: Upload media with curl
        print("  Uploading media with curl...")
        upload_cmd = [
            'curl', '-s', '-X', 'POST',
            '-H', f'Authorization: Bearer {access_token}',
            '-F', f'file=@{image_path}',
            f'{instance_url}/api/v1/media'
        ]
        
        # Run curl command
        result = subprocess.run(upload_cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"  ❌ Curl upload failed: {result.stderr}")
            return None
        
        # Parse JSON response
        try:
            media_data = json.loads(result.stdout)
        except json.JSONDecodeError:
            print(f"  ❌ Failed to parse response: {result.stdout[:200]}")
            return None
            
        media_id = media_data.get('id')
        if not media_id:
            print(f"  ❌ No media ID in response: {media_data}")
            return None
            
        print(f"  ✅ Media uploaded via curl. ID: {media_id}")
        
        # Step 2: Create post with curl
        print("  Creating post with curl...")
        status = f'"{quote_text}"\n\n#tboc #AtulyaWorld'
        
        # Create JSON payload
        payload = {
            "status": status,
            "media_ids": [media_id],
            "visibility": "public"
        }
        
        # Write payload to temporary file to avoid command line length limits
        temp_file = "/tmp/pixelfed_payload.json"
        with open(temp_file, 'w') as f:
            json.dump(payload, f)
        
        post_cmd = [
            'curl', '-s', '-X', 'POST',
            '-H', f'Authorization: Bearer {access_token}',
            '-H', 'Content-Type: application/json',
            '-d', f'@{temp_file}',
            f'{instance_url}/api/v1/statuses'
        ]
        
        result = subprocess.run(post_cmd, capture_output=True, text=True)
        
        # Clean up temp file
        try:
            os.remove(temp_file)
        except:
            pass
        
        if result.returncode != 0:
            print(f"  ❌ Curl post failed: {result.stderr}")
            return None
            
        try:
            post_data = json.loads(result.stdout)
        except json.JSONDecodeError:
            print(f"  ❌ Failed to parse post response: {result.stdout[:200]}")
            return None
            
        post_url = post_data.get('url')
        if post_url:
            print(f"  ✅ Posted successfully: {post_url}")
            return post_url
        else:
            print(f"  ❌ No URL in response: {post_data}")
            return None
            
    except Exception as e:
        print(f"  ❌ Error in curl posting: {e}")
        return None


if __name__ == "__main__":
    # Load configuration from environment variables
    ACCESS_TOKEN = os.getenv("PIXELFED_ACCESS_TOKEN")
    INSTANCE_URL = os.getenv("PIXELFED_INSTANCE_URL", "https://gram.social")
    
    # Check if token is available
    if not ACCESS_TOKEN:
        print("⚠️  WARNING: PIXELFED_ACCESS_TOKEN not found in .env file")
        print("Images will be generated but not posted to Pixelfed.")
        print("To enable posting, create a .env file with:")
        print("PIXELFED_ACCESS_TOKEN=your_token_here")
        print("PIXELFED_INSTANCE_URL=https://gram.social")
    
    # Generate quote images
    print("🖼️  Generating quote images...")
    generated_files = generate_quote_images(
        template_path="templates/template.png",
        quotes_path="quotes/quotes.csv",
        font_regular_path="fonts/CabinetGrotesk-Medium.ttf",
        font_bold_path="fonts/CabinetGrotesk-Bold.ttf",
        output_dir="output",
    )
    
    # Post to Pixelfed if token is available
    if ACCESS_TOKEN and generated_files:
        print(f"\n📤 Posting {len(generated_files)} images to Pixelfed...")
        for i, file_info in enumerate(generated_files, 1):
            print(f"\n--- Image {i}/{len(generated_files)} ---")
            print(f"Processing: {file_info['filename']}")
            post_to_pixelfed_curl(
                image_path=file_info['path'],
                access_token=ACCESS_TOKEN,
                instance_url=INSTANCE_URL,
                quote_text=file_info['quote'],
            )
    elif not ACCESS_TOKEN:
        print("\n✅ Image generation complete. Skipping Pixelfed posting (no token).")
    else:
        print("\n✅ Image generation complete. No images to post.")