from django import forms
from .models import Loki

class LokiForm(forms.ModelForm):
    class Meta:
        model = Loki
        fields = ["title", "content"]


    def clean_title(self):
        data = self.cleaned_data
        title = self.cleaned_data.get("title")
        qs = Loki.objects.filter(title__icontains=title)
        if qs.exists():
            self.add_error("title", f'"{title}" is already taken. Please choose another title.')
        return data

        # return data
        # if title and title.lower().strip() == "the office":
        #     raise forms.ValidationError("Loki is not allowed as a title.")
        # return title
    
    def clean(self):
        cleaned_data = super().clean()
        print('all data', cleaned_data)
        return cleaned_data
      