# facebook_integration/facebook_posting.py
import facebook as fb
from io import BytesIO

def get_facebook_client(access_token):
    return fb.GraphAPI(access_token)

def post_message(access_token, message):
    fb_client = get_facebook_client(access_token)
    fb_client.put_object("me", "feed", message=message)

def post_photo_to_fb(access_token, photo, caption):
    fb_client = fb.GraphAPI(access_token)
    photo_data = BytesIO(photo.read())
    fb_client.put_photo(photo_data, message=caption)

def comment_on_post(access_token, post_id, comment):
    fb_client = get_facebook_client(access_token)
    fb_client.put_object(post_id, "comments", message=comment)

import requests

def get_post_metrics_insights(access_token, post_id, metrics):
    base_url = "https://graph.facebook.com/v20.0/"
    url = f"{base_url}{post_id}/insights"
    params = {
        "access_token": access_token,
        "metric": metrics,
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        insights_data = response.json()
        return insights_data
    except requests.exceptions.HTTPError as err:
        # Handle HTTP errors
        print(f"HTTP error occurred: {err}")
        return None
    except Exception as e:
        # Handle other errors
        print(f"An error occurred: {e}")
        return None
