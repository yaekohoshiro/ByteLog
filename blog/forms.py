from django import forms
from django.contrib.auth.models import User
from .models import Post, Comment, Profile

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'slug', 'category', 'content', 'is_published']
        labels = {
            'title': 'Заголовок статьи',
            'slug': 'URL',
            'category': 'Категория',
            'content': 'Текст статьи',
            'is_published': 'Опубликовать'
        }
        help_texts = {
            'slug': 'Оставьте пустым, чтобы сгенерировать автоматически из заголовка.',
        }
        widgets = {
            'content': forms.Textarea(attrs={'rows': 10}),
        }
    
    def clean_slug(self):
        slug = self.cleaned_data.get('slug')
        if not slug and self.cleaned_data.get('title'):
            from django.utils.text import slugify
            slug = slugify(self.cleaned_data['title'])
        return slug

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        labels = {'text': 'Ваш комментарий'}
        widgets = {
            'text': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Напишите комментарий...'}),
        }

class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField(required=False)
    
    class Meta:
        model = User
        fields = ['username', 'email']
        labels = {
            'username': 'Имя пользователя',
            'email': 'Email'
        }

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['avatar', 'bio']
        labels = {
            'avatar': 'Аватар',
            'bio': 'О себе'
        }
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Расскажите о себе...'}),
        }