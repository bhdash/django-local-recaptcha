from django import forms


class MathCaptchaForm(forms.Form):
    answer = forms.IntegerField(label="Your Answer", min_value=-999, max_value=9999)

    def __init__(self, *args, **kwargs):
        self.session = kwargs.pop('session', None)
        super().__init__(*args, **kwargs)

    def clean_answer(self):
        expected = self.session.get('math_answer') if self.session else None
        given = self.cleaned_data.get('answer')
        if expected is None or given != expected:
            raise forms.ValidationError("Incorrect math answer. Try again.")
        return given


class ImageCaptchaForm(forms.Form):
    selected = forms.CharField(widget=forms.HiddenInput, required=False)

    def __init__(self, *args, **kwargs):
        self.session = kwargs.pop('session', None)
        super().__init__(*args, **kwargs)
        self.fields['selected'].widget.attrs['id'] = 'image-captcha-selected'

    def clean_selected(self):
        expected = self.session.get('image_answer') if self.session else None
        given = self.cleaned_data.get('selected', '')
        if not given:
            raise forms.ValidationError("Please select the matching images.")
        given_set = set(given.split(','))
        expected_set = set(expected) if expected else set()
        if given_set != expected_set:
            raise forms.ValidationError("Incorrect image selection. Try again.")
        return given


class WordCaptchaForm(forms.Form):
    word = forms.CharField(label="Type the word correctly", max_length=20)

    def __init__(self, *args, **kwargs):
        self.session = kwargs.pop('session', None)
        super().__init__(*args, **kwargs)

    def clean_word(self):
        expected = self.session.get('word_answer') if self.session else None
        given = self.cleaned_data.get('word', '').strip().lower()
        if expected is None or given != expected.lower():
            raise forms.ValidationError("Incorrect word. Try again.")
        return given
