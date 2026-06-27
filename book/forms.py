from django import forms
from book.models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model=Book
        fields=['title','author','description','genre','isbn','publication_date']

        widgets={
            'title':forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'ENTER BOOK TITLE'
            }),
            'author':forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'ENTER AUTHOR NAME'
            }),
            'description':forms.Textarea(attrs={
            'class':'form-control',
            'rows':4,
            'placeholder':'ENTER BOOK DESCRIPTION'
            }),
            'genre':forms.Select(attrs={
                'class':'form-control',

            }),
            'isbn':forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'ENTER ISBN'
            }),
            'publication_date':forms.DateInput(attrs={
                'class':'form-control',
                'type':'date'
            })
    }
