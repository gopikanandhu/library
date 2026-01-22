from django import forms

# class BookForm(forms.Form):
#     title=forms.CharField()
#     author=forms.CharField()
#     price=forms.IntegerField()
#     pages=forms.IntegerField()
#     language=forms.CharField()

from books.models import Book
class BookForm(forms.ModelForm):
    class Meta:
        model=Book
        fields='__all__'