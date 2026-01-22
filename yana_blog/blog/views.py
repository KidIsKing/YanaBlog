from django.shortcuts import render


list_info = ["Макасины", "Кроссовки", "Яна лучше всех", "Эту сумку мне муж купил", "Супер!"]


def index(request):
    template_name = 'blog/index.html'
    context = {'list_info': list_info}
    return render(request, template_name, context)


def info(request):
    template_name = 'blog/info.html'
    return render(request, template_name)