from django.http import JsonResponse
from django.shortcuts import render
from django.views import View
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_protect
from .forms import MathCaptchaForm, ImageCaptchaForm, WordCaptchaForm
from .captcha_generators import generate_math_captcha, generate_image_captcha, generate_word_captcha


class CaptchaFormView(View):
    template_name = 'captcha/captcha_form.html'

    def get(self, request):
        self._generate_all(request)
        ctx = self._build_context(request)
        return render(request, self.template_name, ctx)

    def post(self, request):
        math_form = MathCaptchaForm(request.POST, session=request.session)
        image_form = ImageCaptchaForm(request.POST, session=request.session)
        word_form = WordCaptchaForm(request.POST, session=request.session)

        if math_form.is_valid() and image_form.is_valid() and word_form.is_valid():
            self._clear_all(request)
            return render(request, 'captcha/success.html', {'cleaned': request.POST.dict()})

        self._generate_all(request)
        ctx = self._build_context(request)
        ctx['math_form'] = math_form
        ctx['image_form'] = image_form
        ctx['word_form'] = word_form
        return render(request, self.template_name, ctx)

    # ── helpers ──────────────────────────────────────────────

    def _generate_all(self, request):
        math_display, math_answer = generate_math_captcha()
        images, image_challenge, image_answer = generate_image_captcha()
        word_display, word_answer = generate_word_captcha()

        request.session['math_answer'] = math_answer
        request.session['math_display'] = math_display
        request.session['image_answer'] = image_answer
        request.session['image_challenge'] = image_challenge
        request.session['image_data'] = images
        request.session['word_answer'] = word_answer
        request.session['word_display'] = word_display

    def _build_context(self, request):
        return {
            'math_display': request.session.get('math_display'),
            'images': request.session.get('image_data', []),
            'image_challenge': request.session.get('image_challenge'),
            'word_display': request.session.get('word_display'),
            'math_form': MathCaptchaForm(session=request.session),
            'image_form': ImageCaptchaForm(session=request.session),
            'word_form': WordCaptchaForm(session=request.session),
        }

    def _clear_all(self, request):
        keys = [
            'math_answer', 'math_display',
            'image_answer', 'image_challenge', 'image_data',
            'word_answer', 'word_display',
        ]
        for k in keys:
            request.session.pop(k, None)


@csrf_protect
@require_POST
def captcha_refresh(request):
    captcha_type = request.POST.get('type')

    if captcha_type == 'math':
        display, answer = generate_math_captcha()
        request.session['math_answer'] = answer
        request.session['math_display'] = display
        return JsonResponse({'ok': True, 'display': display})

    elif captcha_type == 'image':
        images, challenge, image_answer = generate_image_captcha()
        request.session['image_answer'] = image_answer
        request.session['image_challenge'] = challenge
        request.session['image_data'] = images
        return JsonResponse({
            'ok': True,
            'challenge': challenge,
            'images': [{'svg': img['svg']} for img in images],
        })

    elif captcha_type == 'word':
        display, answer = generate_word_captcha()
        request.session['word_answer'] = answer
        request.session['word_display'] = display
        return JsonResponse({'ok': True, 'display': display})

    return JsonResponse({'ok': False, 'error': 'Unknown captcha type'}, status=400)
