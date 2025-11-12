

from django.contrib import admin
from django.urls import path, include
from bookmarks import views 
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login
from .models import Bookmark
from .forms import BookmarkForm

 

def signup_page(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()  # Save the new user
            # Redirect to login page after successful signup
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})




def login_page(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            # Authenticate the user
            user = form.get_user()
            login(request, user)
            # Redirect to home page after successful login
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})    






@login_required
def home(request):
    # Get all bookmarks that belong to the logged-in user
    all_bookmarks = Bookmark.objects.filter(user=request.user)
    total_count = all_bookmarks.count()  # total number of user's bookmarks

    # Check if user searched for something
    search = request.GET.get('q')

    if search:
        # Filter only bookmarks that contain the search word in title or url
        bookmarks = all_bookmarks.filter(title__icontains=search) | all_bookmarks.filter(url__icontains=search)
        search_count = bookmarks.count()  # how many matched
    else:
        bookmarks = all_bookmarks
        search_count = None  # no search done

    # If the user submitted the add form (POST request)
    if request.method == 'POST':
        # Prevent adding more than 5 bookmarks
        if total_count >= 5:
            return render(request, 'bookmarks/home.html', {
                'bookmarks': bookmarks,
                'form': BookmarkForm(),
                'error': "⚠ You can only add up to 5 bookmarks!",
                'total_count': total_count,
                'search': search,
                'search_count': search_count
            })
        
        # Create a form from submitted data
        form = BookmarkForm(request.POST)
        if form.is_valid():
            # Don't save yet, add user info first
            bookmark = form.save(commit=False)
            bookmark.user = request.user
            bookmark.save()
            return redirect('home')
    else:
        # If not submitting form, just show an empty one
        form = BookmarkForm()

    # Render the home page
    return render(request, 'bookmarks/home.html', {
        'bookmarks': bookmarks,
        'form': form,
        'total_count': total_count,
        'search': search,
        'search_count': search_count
    })


@login_required
def delete_bookmark(request, id):
    bookmark = Bookmark.objects.get(id=id, user=request.user)
    bookmark.delete()
    return redirect('home')

@login_required
def edit_bookmark(request, id):
    bookmark = Bookmark.objects.get(id=id, user=request.user)
    form = BookmarkForm(instance=bookmark)
    if request.method == 'POST':
        form = BookmarkForm(request.POST, instance=bookmark)
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request, 'bookmarks/edit.html', {'form': form})



     git config --global user.email "you@example.com"
  git config --global user.name "Your Name"