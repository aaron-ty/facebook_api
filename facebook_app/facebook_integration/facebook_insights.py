# facebook_integration/facebook_insights.py
import facebook as fb

def get_facebook_client(access_token):
    return fb.GraphAPI(access_token)

def get_post(access_token, post_id):
    fb_client = get_facebook_client(access_token)
    return fb_client.get_object(post_id)

def get_feed(access_token, page_id):
    fb_client = get_facebook_client(access_token)
    return fb_client.get_connections(page_id, "feed")

def get_page_fan_count(access_token, page_id):
    fb_client = get_facebook_client(access_token)
    page_info = fb_client.get_object(id=page_id, fields='fan_count')
    return page_info.get('fan_count')

def get_page_impressions(access_token, page_id):
    fb_client = get_facebook_client(access_token)
    return fb_client.get_object(id=f"{page_id}/insights/page_impressions_unique")

def get_multiple_insights(access_token, page_id, metrics):
    fb_client = get_facebook_client(access_token)
    return fb_client.get_object(id=f"{page_id}/insights", metric=metrics)

def get_post_metrics(access_token, post_id, metrics):
    fb_client = get_facebook_client(access_token)
    return fb_client.get_object(id=f"{post_id}/insights", metric=metrics)
