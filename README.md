# Dribble
Case Study: Dribble Clone
Date:07.12.2026
AIM:
To create a simplified clone of Dribbble (https://dribbble.com/) landing page.

DESIGN STEPS:
Step 1:
Clone the repository from GitHub.

Step 2:
Create Django Admin project.

Step 3:
Create a New App under the Django Admin project.

Step 4:
Design a navigation bar with links: Inspiration, Find Work, Learn Design, Go Pro, Sign In, Sign Up.

Step 5:
Add a catchy headline with a search bar.

Step 6:
Use <div> containers for each dribbble shot thumbnail.

Step 7:
Include designer name and likes count below each image.

Step 8:
Include text like “Find your next design inspiration” with a button (“Join Dribbble” or “Explore”).

Step 9:
Create a footer with your name and register number.

Step 10:
Publish the website in the LocalHost.

PROGRAM :
```
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Dribbble Clone</title>
  <link rel="stylesheet" href="{% static 'css/style.css' %}">
</head>
<body>

<nav class="navbar">
  <a href="#" class="logo">dribbble</a>
  <input type="checkbox" id="menu-toggle">
  <label for="menu-toggle" class="hamburger">&#9776;</label>
  <ul class="nav-links">
    <li><a href="#">Inspiration</a></li>
    <li><a href="#">Find Work</a></li>
    <li><a href="#">Learn Design</a></li>
    <li><a href="#">Go Pro</a></li>
    <li><a href="#">Sign In</a></li>
    <li><a href="#" class="btn-signup">Sign Up</a></li>
  </ul>
</nav>

<header class="hero">
  <h1>Discover the world's top designers &amp; creatives</h1>
  <p>Art is the point of life. Explore the best design work from creators around the globe.</p>
  <form class="search" onsubmit="return false;">
    <input type="text" placeholder="Search for design...">
    <button type="submit">Search</button>
  </form>
</header>

<section class="shots">
  {% for shot in shots %}
  <div class="shot-card">
    <img src="{{ shot.image }}" alt="{{ shot.title }}">
    <div class="shot-info">
      <span class="designer">{{ shot.designer }}</span>
      <span class="likes">&#10084; {{ shot.likes }}</span>
    </div>
  </div>
  {% endfor %}
</section>

<section class="cta">
  <h2>Find your next design inspiration</h2>
  <a href="#" class="btn-join">Join Dribbble</a>
  <a href="#" class="btn-explore">Explore</a>
</section>

<footer>
  <p>&copy; 2026 Syed abdul razzaq s | Reg No: 26009952</p>
</footer>

</body>
</html>
```
OUTPUT:

![alt text](<Screenshot 2026-12-07 102747.png>)

RESULT:
The project for responsive web design in creating a clone of dribble.com is completed successfully.
