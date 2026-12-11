---
layout: homepage
title: Learning hours with a video course
---

# Learning hours with a video course
These learning hours have been made into a video course you can do as an individual, and you use as inspiration for your team sessions. Each card links to a free video course.

<div class="video-course-grid">
{%- for video_course in site.data.video_courses %}
{%- assign course_key = video_course[0] %}
{% include video_course_hover_card.html key=course_key %}
{%- endfor %}
</div>

Additional materials are available for many more learning hours as part of a [Technical Coaching Programme]({% link training/full_package.md %}).
