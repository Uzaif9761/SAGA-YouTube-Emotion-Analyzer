# youtube_comment_extractor_secure.py

import csv
import re
from urllib.parse import urlparse, parse_qs
from googleapiclient.discovery import build


MAX_COMMENTS = 500


# 🔑 Replace with your valid API key
def get_api_key():
    return "AIzaSyB1BQpnXrThtpoZ-hy_kKxw58kDPyaI-EU"


# 🎯 Extract video ID from ANY YouTube URL format
def extract_video_id(url):
    try:
        parsed_url = urlparse(url)

        # youtube.com/watch?v=VIDEO_ID
        if parsed_url.hostname in ["www.youtube.com", "youtube.com"]:
            if parsed_url.path == "/watch":
                return parse_qs(parsed_url.query).get("v", [None])[0]

            # youtube.com/shorts/VIDEO_ID
            if parsed_url.path.startswith("/shorts/"):
                return parsed_url.path.split("/")[2]

            # youtube.com/embed/VIDEO_ID
            if parsed_url.path.startswith("/embed/"):
                return parsed_url.path.split("/")[2]

        # youtu.be/VIDEO_ID
        if parsed_url.hostname == "youtu.be":
            return parsed_url.path.lstrip("/")

        # If user pastes only video ID (11 characters)
        if len(url) == 11:
            return url

        return None

    except Exception:
        return None


# 📥 Fetch comments
def get_comments(url, max_comments=MAX_COMMENTS):

    video_id = extract_video_id(url)

    if not video_id:
        raise ValueError("Invalid YouTube URL")

    youtube = build("youtube", "v3", developerKey=get_api_key())

    comments = []
    next_page_token = None

    while len(comments) < max_comments:
        request = youtube.commentThreads().list(
            part="snippet",
            videoId=video_id,
            maxResults=100,
            pageToken=next_page_token,
            textFormat="plainText"
        )

        response = request.execute()

        for item in response.get("items", []):
            snippet = item["snippet"]["topLevelComment"]["snippet"]

            comments.append({
                "author": snippet["authorDisplayName"],
                "comment": snippet["textDisplay"],
                "likes": snippet["likeCount"]
            })

        next_page_token = response.get("nextPageToken")
        if not next_page_token:
            break

    return comments


# 💾 Save to CSV (Optional)
def save_to_csv(comments, filename="comments.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["author", "comment", "likes"])
        writer.writeheader()
        writer.writerows(comments)


if __name__ == "__main__":
    test_url = input("Enter YouTube URL: ")
    comments = get_comments_from_url(test_url)
    save_to_csv(comments)
    print(f"Extracted {len(comments)} comments successfully.")
