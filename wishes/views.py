from django.shortcuts import render, redirect, get_object_or_404
from .forms import WishForm
from .models import Wish


def home(request):
    if request.method == 'POST':
        form = WishForm(request.POST)
        if form.is_valid():
            wish = form.save()
            return redirect('greeting', pk=wish.pk)
    else:
        form = WishForm()
    return render(request, 'wishes/home.html', {'form': form})

def greeting(request, pk):
    wish = get_object_or_404(Wish, pk=pk)
    return render(request, 'wishes/greeting.html', {'wish': wish})
