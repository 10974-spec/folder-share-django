from django import forms
from .models import SharedItem

class ShareItemForm(forms.ModelForm):
    usernames = forms.CharField(
        required=False,
        help_text="Enter usernames separated by commas (leave empty for public sharing)"
    )
    
    class Meta:
        model = SharedItem
        fields = ['name', 'item_type', 'file', 'folder_path', 'is_public']
        widgets = {
            'item_type': forms.RadioSelect(choices=SharedItem.ITEM_TYPES),
        }