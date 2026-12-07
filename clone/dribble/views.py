from django.shortcuts import render

def index(request):
    shots = [
        {"title": "Mobile App UI",  "designer": "Aarav Mehta",  "likes": 1240, "image": "https://picsum.photos/id/1011/400/300"},
        {"title": "Brand Identity", "designer": "Priya Nair",   "likes": 980,  "image": "https://picsum.photos/id/1025/400/300"},
        {"title": "Web Dashboard",  "designer": "Rahul Verma",  "likes": 1530, "image": "https://picsum.photos/id/1039/400/300"},
        {"title": "Illustration",   "designer": "Sara Khan",    "likes": 760,  "image": "https://picsum.photos/id/1043/400/300"},
        {"title": "Landing Page",   "designer": "Kiran Das",    "likes": 2105, "image": "https://picsum.photos/id/1050/400/300"},
        {"title": "Icon Set",       "designer": "Meera Iyer",   "likes": 645,  "image": "https://picsum.photos/id/1062/400/300"},
        {"title": "Poster Design",  "designer": "Dev Patel",    "likes": 1320, "image": "https://picsum.photos/id/1074/400/300"},
        {"title": "3D Render",      "designer": "Anita Roy",    "likes": 890,  "image": "https://picsum.photos/id/1084/400/300"},
    ]
    return render(request, "dribble.html", {"shots": shots})
# Create your views here.
