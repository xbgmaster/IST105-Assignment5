from django import forms

class InputForm(forms.Form):
    number = forms.FloatField(label='Number (e.g., birth year): ')
    text = forms.CharField(label='Text (e.g., name or secret word)')
