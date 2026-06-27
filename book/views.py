from django.shortcuts import render, redirect
from .forms import BookForm
from .models import Book
from django.contrib import messages
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

@login_required(login_url='signin')
def book_create_view(request):
    form = BookForm()
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book save successfully!')
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'book/book_form.html', {'form': form})

@login_required(login_url='signin')
def book_list_view(request):
    book = Book.objects.all().order_by('-created_at')
    paginator = Paginator(book, 5)   # Show 5 books per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'book/book_list.html', {
        'page_obj': page_obj
    })


@login_required(login_url='signin')
def book_detail_view(request,pk):
    book=Book.objects.get(pk=pk)
    return render(request,'book/book_details.html',{'book':book})


@login_required(login_url='signin')
def book_update_view(request,pk):
    book=Book.objects.get(pk=pk)
    if request.method=='POST':
        form=BookForm(request.POST,instance=book)
        if form.is_valid():
            form.save()
            messages.success(request,'Book updated successfully !')
            return redirect('book_list')
    else:
        form=BookForm(instance=book)
        return render(request,'book/book_form.html',{'form':form})


@login_required(login_url='signin') 
def book_delete_view(request,pk):
        book=Book.objects.get(pk=pk)
        book.delete()
        messages.success(request,'Book deleted successfully !')
        return redirect('book_list')