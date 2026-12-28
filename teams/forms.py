from django import forms
from .models import TeamApplication


class TeamApplicationForm(forms.ModelForm):

    class Meta:
        model = TeamApplication
        fields = ['message']

        widgets = {
            'message': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Why do you want to join this project?'
            })
        }
    def __init__(self, *args, **kwargs):
       super().__init__(*args, **kwargs)
       self.fields['message'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Explain your skills, experience and interest...',
        'rows': 5
    })    