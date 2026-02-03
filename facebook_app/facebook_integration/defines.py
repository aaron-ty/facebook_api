# defines.py

import requests
import json
import time

def getCreds() :
	""" Get creds required for use in the applications
	
	Returns:
		dictonary: credentials needed globally

	"""

	creds = dict() # dictionary to hold everything
	creds['access_token'] = 'EAAOXUCrx0g0BO8EWoZBmV2aHx3IoBK6TtnP3xH10lPqEdrPfqHqdOvzaIZBS8N9eZATDVcpRagScBHrJ7jTjGacR5jeL4hzoSKGe8goTnKeZAsvtuCSlMq7PWvlf6rpuHaVQnZBPskmP4UVbZApfEYkIFOWf5FiUDC3DGpYoa0LccMFAO8gxOkDWsgHeIj6goX27AU8Ulu' # access token for use with all api calls
	creds['graph_domain'] = 'https://graph.facebook.com/' # base domain for api calls
	creds['graph_version'] = 'v19.0' # version of the api we are hitting
	creds['endpoint_base'] = creds['graph_domain'] + creds['graph_version'] + '/' # base endpoint with domain and version
	creds['instagram_account_id'] = '17841466857173651' # users instagram account id
	

	return creds

def makeApiCall(url, endpointParams, type):
    """Request data from endpoint with params

    Args:
        url: string of the url endpoint to make request from
        endpointParams: dictionary keyed by the names of the url parameters

    Returns:
        object: data from the endpoint
    """

    if type == 'POST':  # post request
        response = requests.post(url, endpointParams)
    else:  # get request
        response = requests.get(url, endpointParams)

    response_data = {
        'url': url,
        'endpoint_params': endpointParams,
        'json_data': None,
        'json_data_pretty': None
    }

    try:
        response_data['json_data'] = response.json()
        response_data['json_data_pretty'] = json.dumps(response_data['json_data'], indent=4)
    except json.JSONDecodeError:
        # Unable to parse response as JSON
        pass

    return response_data


def getUserMedia(params, pagingUrl=''):
    """ Get user's media from Instagram."""
    endpointParams = {
        'fields': 'id,caption,media_type,media_url,permalink,thumbnail_url,timestamp,username',
        'access_token': params['access_token']
    }

    if pagingUrl == '':
        url = params['endpoint_base'] + params['instagram_account_id'] + '/media'
    else:
        url = pagingUrl

    response = makeApiCall(url, endpointParams, 'GET')
    print("Response:", response)  # Print the response before returning
    return response

def getUserInsights(params):
    """Get user's insights from Facebook."""

    endpointParams = {
        'metric': 'follower_count,impressions,profile_views,reach',
        'period': 'day',
        'access_token': params['access_token']
    }

    url = params['endpoint_base'] + params['instagram_account_id'] + '/insights'

    return makeApiCall(url, endpointParams, 'GET')

def getMediaInsights(params):
    """Get insights for a specific media ID from Instagram."""

    endpointParams = {
        'metric': params['metric'],
        'access_token': params['access_token']
    }

    url = params['endpoint_base'] + params['latest_media_id'] + '/insights'

    return makeApiCall(url, endpointParams, 'GET')

def postContent(params):
    """Post content to Instagram."""
    endpointParams = {
        'access_token': params['access_token']
    }

    # Decide media type based on user input
    if params['content_type'] == 'story':
        url = params['endpoint_base'] + params['instagram_account_id'] + '/media'
        endpointParams['image_url'] = params['media_url']
    elif params['content_type'] == 'picture':
        url = params['endpoint_base'] + params['instagram_account_id'] + '/media'
        endpointParams['image_url'] = params['media_url']
        endpointParams['caption'] = params.get('caption', '')
    elif params['content_type'] == 'reel':
        url = params['endpoint_base'] + params['instagram_account_id'] + '/media'
        endpointParams['video_url'] = params['media_url']
        endpointParams['caption'] = params.get('caption', '')

    response = makeApiCall(url, endpointParams, 'POST')
    return response