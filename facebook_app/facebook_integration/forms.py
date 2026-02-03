from django import forms

class PostMessageForm(forms.Form):
    MESSAGE = forms.CharField(widget=forms.Textarea, label='Message')

class PostPhotoForm(forms.Form):
    PHOTO = forms.ImageField(label='Photo')
    CAPTION = forms.CharField(widget=forms.Textarea, label='Caption')

class PostReelForm(forms.Form):
    VIDEO = forms.URLField(label='Video URL')
    CAPTION = forms.CharField(widget=forms.Textarea, label='Caption')

class PostStoryForm(forms.Form):
    IMAGE = forms.URLField(label='Image URL')
    CAPTION = forms.CharField(widget=forms.Textarea, label='Caption')

class CommentForm(forms.Form):
    POST_ID = forms.CharField(label='Post ID')
    COMMENT = forms.CharField(widget=forms.Textarea, label='Comment')

class PostContentForm(forms.Form):
    CONTENT_CHOICES = [
        ('STORIES', 'Story'),
        ('IMAGE', 'Picture'),
        ('REELS', 'Reel'),
    ]

    content_type = forms.ChoiceField(choices=CONTENT_CHOICES, label='Select Content Type')
    media_url = forms.URLField(label='Media URL')
    caption = forms.CharField(widget=forms.Textarea, label='Caption', required=False)
